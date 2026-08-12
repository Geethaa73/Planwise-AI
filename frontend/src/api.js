
const API = 'http://localhost:8000/api';

async function request(path, options = {}) {
  const response = await fetch(API + path, {
    headers: {
      'Content-Type': 'application/json',
      ...(options.headers || {}),
    },
    ...options,
  });

  if (!response.ok) {
    let message = 'Request failed';

    try {
      const data = await response.json();
      message = data.detail || message;
    } catch {
      // Keep default error message
    }

    throw new Error(message);
  }

  return response.json();
}

export const register = (data) =>
  request('/auth/register', {
    method: 'POST',
    body: JSON.stringify(data),
  });

export const login = (data) =>
  request('/auth/login', {
    method: 'POST',
    body: JSON.stringify(data),
  });

export const getPlans = () =>
  request('/plans');

export const recommend = (data) =>
  request('/recommend', {
    method: 'POST',
    body: JSON.stringify(data),
  });

export const getHistory = (id) =>
  request(`/chat/history/${id}`);

export const getChat = (id) =>
  request(`/chat/${id}`);

export const sendChat = (data) =>
  request('/chat', {
    method: 'POST',
    body: JSON.stringify(data),
  });

