import axios from 'axios';

const API_BASE = process.env.REACT_APP_API_BASE || 'http://localhost:5000/api/auth';

export const signup = async (formData) => {
  const url = `${API_BASE}/signup`;
  const result = await axios.post(url, formData);
  return result.data;
};

export const login = async (formData) => {
  const url = `${API_BASE}/login`;
  const result = await axios.post(url, formData);
  return result.data;
};

export const fetchProfile = async (email) => {
  const url = `${API_BASE}/profile?email=${encodeURIComponent(email)}`;
  const result = await axios.get(url);
  return result.data;
};
