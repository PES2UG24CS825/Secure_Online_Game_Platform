import axios from "axios";

const API_BASE = "http://localhost:5000/api/auth";

export const login = async (payload) => {
  const res = await axios.post(`${API_BASE}/login`, payload);
  return res.data;
};

export const signup = async (payload) => {
  const res = await axios.post(`${API_BASE}/signup`, payload);
  return res.data;
};

// ================= PROFILE =================
export const fetchProfile = async (email) => {
  try {
    const res = await axios.get(
      `${API_BASE}/profile?email=${encodeURIComponent(email)}`
    );
    return res.data;
  } catch (err) {
    console.error("Profile Error:", err);
    throw err;
  }
};