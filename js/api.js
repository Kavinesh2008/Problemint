// API Client for PROBLEMINT Backend
const _metaApiBase = (typeof document !== 'undefined')
    ? document.querySelector('meta[name="api-base-url"]')?.getAttribute('content')?.trim()
    : '';
const _isLocalHost = (typeof window !== 'undefined')
    && ['localhost', '127.0.0.1'].includes(window.location.hostname);
const API_BASE = (
    window.PROBLEMINT_API_BASE
    || (_isLocalHost ? '/api' : _metaApiBase)
    || 'https://problemint-api-test.onrender.com/api'
).replace(/\/$/, '');
const BACKEND_ORIGIN = /^https?:\/\//i.test(API_BASE) ? new URL(API_BASE).origin : '';

const Api = {
    getHealth() { return this.get('/health'); },
    checkAuth() { return this.get('/check-auth'); },
    resolveMediaUrl(path) {
        if (!path) return '';
        if (/^(https?:|blob:|data:)/i.test(path)) return path;
        if (BACKEND_ORIGIN && path.startsWith('/')) return `${BACKEND_ORIGIN}${path}`;
        return path;
    },

    async request(url, options = {}) {
        const controller = new AbortController();
        const timeoutMs = options.timeoutMs || 25000;
        const timer = setTimeout(() => controller.abort(), timeoutMs);
        try {
            const { timeoutMs: _ignored, ...fetchOpts } = options;
            const res = await fetch(url, {
                credentials: 'include',
                signal: controller.signal,
                ...fetchOpts
            });
            return await this.parseResponse(res);
        } catch (e) {
            if (e && e.name === 'AbortError') {
                const timeoutErr = new Error('The server is taking longer than expected to respond (it may be waking up). Please try again.');
                timeoutErr.isNetworkError = true;
                throw timeoutErr;
            }
            if (e && (e.name === 'TypeError' || /failed to fetch|networkerror/i.test(e.message || ''))) {
                const netErr = new Error("We're having trouble connecting to the server. Please try again.");
                netErr.isNetworkError = true;
                throw netErr;
            }
            throw e;
        } finally {
            clearTimeout(timer);
        }
    },
    async parseResponse(res) {
        const text = await res.text();
        let data = null;
        if (text) {
            try {
                data = JSON.parse(text);
            } catch (_) {
                data = null;
            }
        }
        if (!res.ok) {
            if (data && typeof data === 'object') {
                throw data;
            }
            const snippet = (text || '').trim().slice(0, 120);
            throw new Error(snippet ? `HTTP ${res.status}: ${snippet}` : `HTTP error! status: ${res.status}`);
        }
        if (data === null && text) {
            throw new Error('Server returned an unexpected non-JSON response.');
        }
        return data;
    },

    async get(endpoint) {
        try {
            return await this.request(`${API_BASE}${endpoint}`);
        } catch (e) {
            console.error('API GET Error:', e);
            throw e;
        }
    },

    async post(endpoint, data) {
        try {
            return await this.request(`${API_BASE}${endpoint}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
        } catch (e) {
            console.error('API POST Error:', e);
            throw e;
        }
    },

    async put(endpoint, data) {
        try {
            return await this.request(`${API_BASE}${endpoint}`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
        } catch (e) {
            console.error('API PUT Error:', e);
            throw e;
        }
    },

    async delete(endpoint) {
        try {
            return await this.request(`${API_BASE}${endpoint}`, {
                method: 'DELETE'
            });
        } catch (e) {
            console.error('API DELETE Error:', e);
            throw e;
        }
    },

    // Specific domain API calls
    getUsers() { return this.get('/users'); },
    getMe() { return this.get('/me'); },
    login(credentials) {
        if (typeof credentials === 'object') return this.post('/login', credentials);
        return this.post('/login', { userId: credentials });
    },
    logout() { return this.post('/logout'); },
    register(userData) { return this.post('/register', userData); },
    forgotPassword(email) { return this.post('/forgot-password', { email }); },
    resetPassword(data) { return this.post('/reset-password', data); },

    // Google OAuth
    getGoogleConfig() { return this.get('/auth/google/config'); },
    getGoogleAuthUrl() { return this.get('/auth/google/url'); },
    verifyGoogleToken(credential) { return this.post('/auth/google/verify', { credential }); },
    demoGoogleLogin(data) { return this.post('/auth/google/demo', data || {}); },

    // Photo Upload & Attachments
    async uploadPhotos(formData) {
        try {
            return await this.request(`${API_BASE}/upload`, {
                method: 'POST',
                body: formData
            });
        } catch (e) {
            console.error('API Upload Error:', e);
            throw e;
        }
    },

    // Settings & Security
    getSettings() { return this.get('/settings'); },
    saveSettings(settingsData) { return this.post('/settings', settingsData); },
    changePassword(pwData) { return this.post('/settings/change-password', pwData); },

    // Org Admin User Management
    getAdminUsers(params = '') { return this.get(`/admin/users${params ? '?' + params : ''}`); },
    createAdminUser(userData) { return this.post('/admin/users', userData); },
    updateAdminUser(id, userData) { return this.put(`/admin/users/${id}`, userData); },
    deactivateAdminUser(id) { return this.delete(`/admin/users/${id}`); },
    resetAdminUserPassword(id, newPassword) { return this.post(`/admin/users/${id}/reset-password`, { newPassword }); },
    bulkImportUsers(usersList) { return this.post('/admin/users/bulk-import', { users: usersList }); },

    // Dashboard & Analytics
    getDashboardStats() { return this.get('/dashboard/stats'); },
    getAnalytics() { return this.get('/analytics'); },

    // Complaints & Pre-Submission Troubleshooting
    getComplaints(params = '') { return this.get(`/complaints${params ? '?' + params : ''}`); },
    getComplaintById(id) { return this.get(`/complaints/${id}`); },
    analyzeComplaint(text) { return this.post('/complaints/analyze', { text }); },
    preTroubleshoot(data) { return this.post('/complaints/pre-troubleshoot', data); },
    logSelfServiceResolved(data) { return this.post('/complaints/self-service-resolved', data); },
    getPreResolution(category, location) { return this.post('/complaints/pre-resolution', { category, location }); },
    findSimilar(text, category, location) { return this.post('/complaints/similar', { text, category, location }); },
    createComplaint(complaintData) { return this.post('/complaints', complaintData); },
    acknowledgeComplaint(id) { return this.post(`/complaints/${id}/acknowledge`, {}); },
    updateComplaintStatus(id, data) { return this.post(`/complaints/${id}/update-status`, data); },

    // Escalations
    checkEscalations() { return this.post('/admin/escalation-check', {}); },
    getEscalations() { return this.get('/admin/escalations'); },

    // Incidents, Resolutions & Verification
    getIncidents() { return this.get('/incidents'); },
    getIncidentById(id) { return this.get(`/incidents/${id}`); },
    getResolutions() { return this.get('/resolutions'); },
    createResolution(resData) { return this.post('/resolutions', resData); },
    submitVerification(verifData) { return this.post('/verification', verifData); },

    // Knowledge & Prevention
    getKnowledge(params = '') { return this.get(`/knowledge${params ? '?' + params : ''}`); },
    getPrevention() { return this.get('/prevention'); },
    updatePreventionAction(recId, actionData) { return this.post(`/prevention/${recId}/action`, actionData); },

    // Copilot & Notifications
    askCopilot(query) { return this.post('/copilot', { query }); },
    getNotifications() { return this.get('/notifications'); },
    markNotificationsRead(ids) { return this.post('/notifications/read', ids ? { ids } : {}); }
};

