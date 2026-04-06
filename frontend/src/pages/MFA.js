import React, { useState } from 'react';
import { useLocation } from 'react-router-dom';
import axios from 'axios';
import '../styles/login.css';

const MFA = () => {
  const location = useLocation();
  const email = location.state?.email;

  const [otp, setOtp] = useState('');
  const [error, setError] = useState('');

  const handleVerify = async (e) => {
    e.preventDefault();

    try {
      const res = await axios.post(
        "http://localhost:5000/api/auth/verify-otp",
        { email, otp }
      );

      if (res.data.status === "success") {
        localStorage.setItem("authEmail", email);

        // 🔥 FORCE REDIRECT
        window.location.href = "/dashboard";

      } else {
        setError("Invalid OTP");
      }

    } catch (err) {
      setError("Verification failed");
    }
  };

  if (!email) return <h2>Invalid access</h2>;

  return (
    <main className="auth-layout">
      <div className="auth-split">
        <aside className="auth-left" />

        <section className="auth-right">
          <div className="auth-card">

            <h1>MFA Verification</h1>
            <p>OTP sent to {email}</p>

            <form onSubmit={handleVerify}>
              <input type="text" placeholder="Enter OTP"
                onChange={(e) => setOtp(e.target.value)} required />

              <button type="submit">Verify OTP</button>

              {error && <p className="error-message">{error}</p>}
            </form>

          </div>
        </section>
      </div>
    </main>
  );
};

export default MFA;