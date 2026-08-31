/**
 * GameForge Asynchronous API Client.
 * Provides fetch wrappers for REST API interaction with automatic JSON parsing & error toasts.
 */
class APIClient {
  static async get(url) {
    return APIClient.request(url, { method: 'GET' });
  }

  static async post(url, data = {}) {
    return APIClient.request(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    });
  }

  static async put(url, data = {}) {
    return APIClient.request(url, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    });
  }

  static async delete(url) {
    return APIClient.request(url, { method: 'DELETE' });
  }

  static async request(url, options = {}) {
    try {
      const response = await fetch(url, options);
      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        const errorMsg = data.error || data.message || `HTTP Error ${response.status}`;
        if (window.ToastManager) {
          ToastManager.error(errorMsg, 'API Request Failed');
        }
        throw new Error(errorMsg);
      }

      return data;
    } catch (err) {
      console.error(`API Request Error [${url}]:`, err);
      throw err;
    }
  }
}

window.APIClient = APIClient;
