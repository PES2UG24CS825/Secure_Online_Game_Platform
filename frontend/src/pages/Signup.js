import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { signup } from '../js/auth';
import '../styles/login.css';

const Signup = () => {
  const navigate = useNavigate();
  const [email, setEmail] = useState('');
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [status, setStatus] = useState('');

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError('');
    setStatus('');

    try {
      const payload = { email, username, password };
      const response = await signup(payload);
      if (response.success) {
        setStatus('Account created! Redirecting to Login...');
        navigate('/login');
      } else {
        setError(response.message || 'Unable to sign up.');
      }
    } catch (err) {
      console.error(err);
      setError(err.response?.data?.message || 'Server error while signing up.');
    }
  };

  const handleSocialLogin = (provider) => {
    alert(`Simulated sign up with ${provider}. Connect real OAuth provider here.`);
  };


  return (
    <main className="auth-layout">
      <div className="auth-split">
        <aside className="auth-left" aria-label="Visual placeholder" />
        <section className="auth-right">
          <div className="auth-card">
            <h1>Create account</h1>
            <p>Register to join the secure FPS platform.</p>
            
            <form onSubmit={handleSubmit}>
              <label>
                Username
                <input type="text" value={username} onChange={(e) => setUsername(e.target.value)} required minLength={2} />
              </label>
              <label>
                Email
                <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
              </label>
              <label>
                Password
                <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} required minLength={6} />
              </label>

              <button type="submit">Sign Up</button>
              {status && <p className="success-message">{status}</p>}
              {error && <p className="error-message">{error}</p>}
            </form>
          <p className="link-row">
            Already a player? <Link to="/login">Login</Link>
          </p>
          <div className="social-row">
              <button type="button" className="social-btn google" onClick={() => handleSocialLogin('Google')}>
                Sign up with Google
              </button>
              <button type="button" className="social-btn facebook" onClick={() => handleSocialLogin('Facebook')}>
                Sign up with Facebook
              </button>
            </div>
        </div>
      </section>
    </div>
  </main>
  );
};

export default Signup;
