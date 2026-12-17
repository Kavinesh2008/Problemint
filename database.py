import sqlite3
import os
import shutil
import tempfile
import threading
import logging

logger = logging.getLogger('problemint.database')

# Central DEMO_MODE Configuration Switch:
# Set DEMO_MODE = True for faculty demonstration with 12 connected records (database_demo.db)
# Set DEMO_MODE = False for original full institutional dataset (database.db)
DEMO_MODE = os.environ.get('DEMO_MODE', 'true').lower() in ('true', '1', 'yes')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IS_SERVERLESS = bool(os.environ.get('VERCEL') or os.environ.get('VERCEL_ENV'))
IS_RENDER = bool(os.environ.get('RENDER'))

_db_init_lock = threading.Lock()
_db_initialized_path = None
_db_storage_info = {
    'mode': 'local',
    'persistent': True,
    'fallbackReason': None
}


def _is_dir_writable(path):
    return os.path.isdir(path) and os.access(path, os.W_OK)


def _ensure_writable_dir(dir_path):
    if not dir_path:
        return True
    try:
        os.makedirs(dir_path, exist_ok=True)
        return _is_dir_writable(dir_path)
    except OSError:
        return False


def get_source_db_path():
    filename = 'database_demo.db' if DEMO_MODE else 'database.db'
    return os.path.join(BASE_DIR, filename)


def get_db_path():
    global _db_storage_info
    filename = 'database_demo.db' if DEMO_MODE else 'database.db'
    custom_path = (os.environ.get('PROBLEMINT_DB_PATH') or '').strip()

    if custom_path:
        parent_dir = os.path.dirname(os.path.abspath(custom_path))
        if _ensure_writable_dir(parent_dir):
            _db_storage_info = {
                'mode': 'persistent',
                'persistent': True,
                'fallbackReason': None
            }
            return custom_path

        msg = (
            f"Configured PROBLEMINT_DB_PATH '{custom_path}' is not writable "
            "(persistent disk not mounted or permission denied)."
        )
        logger.warning("%s Falling back to ephemeral temp storage.", msg)
        if os.environ.get('REQUIRE_PERSISTENT_DB', '').lower() in ('1', 'true', 'yes'):
            raise RuntimeError(msg)

        fallback_name = os.path.basename(custom_path) or filename
        _db_storage_info = {
            'mode': 'ephemeral',
            'persistent': False,
            'fallbackReason': (
                'Configured PROBLEMINT_DB_PATH is unavailable; using ephemeral temporary storage '
                '(data will reset on restart).'
            )
        }
        return os.path.join(tempfile.gettempdir(), fallback_name)

    if IS_SERVERLESS or IS_RENDER or not _is_dir_writable(BASE_DIR):
        _db_storage_info = {
            'mode': 'ephemeral',
            'persistent': False,
            'fallbackReason': 'Running without a mounted persistent disk; using ephemeral temporary storage.'
        }
        return os.path.join(tempfile.gettempdir(), filename)

    _db_storage_info = {
        'mode': 'local',
        'persistent': True,
        'fallbackReason': None
    }
    return os.path.join(BASE_DIR, filename)


def get_db_status():
    get_db_path()
    return dict(_db_storage_info)


DB_PATH = get_db_path()


def _db_has_users(db_path):
    if not os.path.exists(db_path) or os.path.getsize(db_path) == 0:
        return False
    try:
        check_conn = sqlite3.connect(db_path, timeout=5.0)
        cur = check_conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
        if not cur.fetchone():
            check_conn.close()
            return False
        cur.execute("SELECT COUNT(*) FROM users")
        count = cur.fetchone()[0]
        check_conn.close()
        return count > 0
    except Exception:
        return False


def _ensure_db_ready():
    global _db_initialized_path
    db_path = get_db_path()
    if _db_initialized_path == db_path and os.path.exists(db_path):
        return

    with _db_init_lock:
        if _db_initialized_path == db_path and os.path.exists(db_path):
            return

        parent_dir = os.path.dirname(os.path.abspath(db_path))
        os.makedirs(parent_dir, exist_ok=True)
        source_path = get_source_db_path()

        if not _db_has_users(db_path):
            tmp_seed_path = f"{db_path}.init.{os.getpid()}.tmp"
            try:
                if db_path != source_path and os.path.exists(source_path) and os.path.getsize(source_path) > 0:
                    shutil.copy2(source_path, tmp_seed_path)
                elif DEMO_MODE:
                    from create_demo_database import build_demo_db
                    build_demo_db(tmp_seed_path)
                else:
                    init_db(tmp_seed_path)
                    from init_db import seed_data
                    seed_data(tmp_seed_path)

                init_db(tmp_seed_path)
                if not _db_has_users(db_path):
                    os.replace(tmp_seed_path, db_path)
            finally:
                if os.path.exists(tmp_seed_path):
                    try:
                        os.remove(tmp_seed_path)
                    except OSError:
                        pass

        init_db(db_path)
        _db_initialized_path = db_path


def get_db():
    _ensure_db_ready()
    conn = sqlite3.connect(get_db_path(), timeout=15.0)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute('PRAGMA busy_timeout = 10000')
        conn.execute('PRAGMA foreign_keys = ON')
        conn.execute('PRAGMA journal_mode = WAL')
    except Exception:
        pass
    return conn

def ensure_notification_reads(conn):
    conn.execute('''
    CREATE TABLE IF NOT EXISTS notification_reads (
        user_id INTEGER NOT NULL,
        timeline_id INTEGER NOT NULL,
        read_at TEXT NOT NULL,
        PRIMARY KEY (user_id, timeline_id),
        FOREIGN KEY (user_id) REFERENCES users (id),
        FOREIGN KEY (timeline_id) REFERENCES complaint_timeline (id)
    )
    ''')

def init_db(db_path=None):
    target_path = db_path or get_db_path()
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    conn = sqlite3.connect(target_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS organizations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL DEFAULT 'password123',
        role TEXT NOT NULL,
        user_type TEXT NOT NULL DEFAULT 'Student',
        roll_number TEXT,
        employee_id TEXT,
        designation TEXT,
        status TEXT NOT NULL DEFAULT 'Active',
        organization_id INTEGER,
        department TEXT,
        created_at TEXT,
        last_login_at TEXT,
        FOREIGN KEY (organization_id) REFERENCES organizations (id)
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS user_settings (
        user_id INTEGER PRIMARY KEY,
        full_name TEXT,
        notify_forwarding INTEGER DEFAULT 1,
        notify_seen INTEGER DEFAULT 1,
        notify_resolution INTEGER DEFAULT 1,
        notify_escalation INTEGER DEFAULT 1,
        ai_threshold INTEGER DEFAULT 75,
        sla_window TEXT DEFAULT '24 Hours (Standard)',
        updated_at TEXT,
        FOREIGN KEY (user_id) REFERENCES users (id)
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS departments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        organization_id INTEGER,
        head_person TEXT,
        FOREIGN KEY (organization_id) REFERENCES organizations (id)
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS incidents (
        incident_id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        category TEXT NOT NULL,
        location TEXT NOT NULL,
        department TEXT NOT NULL,
        severity TEXT NOT NULL,
        status TEXT NOT NULL,
        first_reported_at TEXT,
        last_reported_at TEXT,
        complaint_count INTEGER DEFAULT 1,
        affected_users INTEGER DEFAULT 1,
        pattern_detected TEXT,
        possible_root_cause TEXT,
        root_cause_confidence REAL DEFAULT 0.85,
        assigned_team TEXT,
        resolution_status TEXT DEFAULT 'Pending'
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS complaints (
        id TEXT PRIMARY KEY,
        original_complaint_id TEXT NOT NULL,
        user_id INTEGER NOT NULL,
        description TEXT NOT NULL,
        category TEXT NOT NULL,
        subcategory TEXT,
        department TEXT NOT NULL,
        assigned_person TEXT NOT NULL,
        location TEXT NOT NULL,
        priority TEXT NOT NULL,
        status TEXT NOT NULL,
        seen INTEGER DEFAULT 0,
        seen_at TEXT,
        seen_by TEXT,
        first_viewed_at TEXT,
        assigned_at TEXT,
        acknowledged_at TEXT,
        acknowledged_by TEXT,
        acknowledgement_deadline TEXT,
        resolution_note TEXT,
        escalated INTEGER DEFAULT 0,
        escalation_level INTEGER DEFAULT 0,
        escalated_at TEXT,
        escalation_reason TEXT,
        incident_id TEXT,
        source TEXT DEFAULT 'Web',
        has_evidence INTEGER DEFAULT 0,
        evidence_provenance TEXT DEFAULT 'User Submission',
        user_verified INTEGER DEFAULT 0,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users (id),
        FOREIGN KEY (incident_id) REFERENCES incidents (incident_id)
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS self_service_resolutions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        problem_type TEXT NOT NULL,
        location TEXT,
        solution_used TEXT NOT NULL,
        resolved_at TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users (id)
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS complaint_timeline (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        complaint_id TEXT NOT NULL,
        status TEXT NOT NULL,
        description TEXT NOT NULL,
        updated_by TEXT NOT NULL,
        timestamp TEXT NOT NULL,
        FOREIGN KEY (complaint_id) REFERENCES complaints (id)
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS notification_reads (
        user_id INTEGER NOT NULL,
        timeline_id INTEGER NOT NULL,
        read_at TEXT NOT NULL,
        PRIMARY KEY (user_id, timeline_id),
        FOREIGN KEY (user_id) REFERENCES users (id),
        FOREIGN KEY (timeline_id) REFERENCES complaint_timeline (id)
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS resolutions (
        resolution_id TEXT PRIMARY KEY,
        incident_id TEXT NOT NULL,
        attempt_number INTEGER DEFAULT 1,
        action_taken TEXT NOT NULL,
        performed_by TEXT NOT NULL,
        performed_at TEXT NOT NULL,
        action_type TEXT,
        outcome TEXT,
        success INTEGER DEFAULT 0,
        resolution_time_hours REAL DEFAULT 2.0,
        verification_status TEXT DEFAULT 'Not Verified',
        user_feedback_summary TEXT,
        follow_up_required INTEGER DEFAULT 0,
        incident_final_status TEXT DEFAULT 'In Progress',
        FOREIGN KEY (incident_id) REFERENCES incidents (incident_id)
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS knowledge_base (
        knowledge_id TEXT PRIMARY KEY,
        incident_id TEXT,
        problem_type TEXT NOT NULL,
        problem_description TEXT NOT NULL,
        location TEXT NOT NULL,
        root_cause TEXT NOT NULL,
        root_cause_confidence REAL DEFAULT 0.90,
        solution_attempted TEXT,
        successful_solution TEXT NOT NULL,
        failed_solution TEXT,
        outcome TEXT,
        resolution_time_hours REAL DEFAULT 4.0,
        success_rate TEXT DEFAULT '100%',
        lesson_learned TEXT,
        recommended_future_action TEXT,
        created_from_incident TEXT,
        last_updated TEXT
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS prevention_recommendations (
        recommendation_id TEXT PRIMARY KEY,
        incident_id TEXT,
        problem TEXT NOT NULL,
        recommendation TEXT NOT NULL,
        reason TEXT NOT NULL,
        evidence TEXT,
        risk_level TEXT DEFAULT 'Medium',
        priority TEXT DEFAULT 'Medium',
        expected_impact TEXT,
        suggested_timeline TEXT,
        responsible_department TEXT NOT NULL,
        recommended_action_type TEXT,
        status TEXT DEFAULT 'Approved',
        created_at TEXT,
        based_on_previous_incident INTEGER DEFAULT 1,
        supporting_complaint_count INTEGER DEFAULT 1,
        decision_note TEXT,
        reviewed_by TEXT,
        reviewed_at TEXT
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS complaint_attachments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        complaint_id TEXT NOT NULL,
        original_filename TEXT NOT NULL,
        stored_filename TEXT NOT NULL,
        file_path TEXT NOT NULL,
        file_size INTEGER NOT NULL,
        mime_type TEXT NOT NULL,
        uploaded_at TEXT NOT NULL,
        FOREIGN KEY (complaint_id) REFERENCES complaints (id)
    );
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS password_resets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT NOT NULL,
        reset_code TEXT NOT NULL,
        created_at TEXT NOT NULL,
        expires_at TEXT NOT NULL,
        used INTEGER DEFAULT 0
    );
    ''')

    # Apply non-destructive schema migrations and performance indexes
    apply_migrations(conn)

    conn.commit()
    conn.close()

def apply_migrations(conn):
    cursor = conn.cursor()

    # 1. Add google_id and avatar_url to users if missing
    cursor.execute("PRAGMA table_info(users)")
    user_columns = [col['name'] for col in cursor.fetchall()]
    if 'google_id' not in user_columns:
        try:
            cursor.execute("ALTER TABLE users ADD COLUMN google_id TEXT")
        except Exception:
            pass
    if 'avatar_url' not in user_columns:
        try:
            cursor.execute("ALTER TABLE users ADD COLUMN avatar_url TEXT")
        except Exception:
            pass

    # 2. Performance Indexes
    try:
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_complaints_user_id ON complaints(user_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_complaints_dept ON complaints(department)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_complaints_status ON complaints(status)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_complaints_created ON complaints(created_at)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_attachments_cmp ON complaint_attachments(complaint_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)")
    except Exception:
        pass

    # 3. Replace generic student label with authentic user profile name
    try:
        cursor.execute("UPDATE users SET name = 'Kavin M' WHERE email = 'student@college.edu' AND name = 'Student User'")
    except Exception:
        pass

    conn.commit()

