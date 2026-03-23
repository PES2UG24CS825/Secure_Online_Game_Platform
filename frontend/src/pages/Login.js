import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { login } from '../js/auth';
import '../styles/login.css';

const Login = () => {
  const navigate = useNavigate();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [status, setStatus] = useState('');

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError('');
    setStatus('');

    try {
      const payload = { email, password };
      const response = await login(payload);
      if (response.success) {
        localStorage.setItem('authEmail', email);
        localStorage.setItem('authUsername', response.user.username);
        setStatus('Login successful! Redirecting...');
        navigate('/dashboard');
      } else {
        setError(response.message || 'Failed to login.');
      }
    } catch (err) {
      console.error(err);
      setError(err.response?.data?.message || 'Server error while logging in.');
    }
  };

  const handleSocialLogin = (provider) => {
    alert(`Simulated login with ${provider}. Connect real OAuth provider here.`);
  };


  return (
    <main className="auth-layout">
      <div className="auth-split">
        <aside className="auth-left" aria-label="Visual placeholder" />
        <section className="auth-right">
          <div className="auth-card">
            <h1>Welcome back!</h1>
            <p>Sign in to access your secure FPS dashboard.</p>
          
            <form onSubmit={handleSubmit}>
              <label>
                Email
                <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
              </label>
              <label>
                Password
                <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} required minLength={6} />
              </label>

              <button type="submit">Login</button>
              {status && <p className="success-message">{status}</p>}
              {error && <p className="error-message">{error}</p>}
            </form>
          <p className="link-row">
            New player? <Link to="/signup">Create your account</Link>
          </p>
          <div className="social-row">
          <button type="button" className="social-btn google" onClick={() => handleSocialLogin('www.google.com')}>
          Sign in with Google </button>
          <button type="button" className="social-btn facebook" onClick={() => handleSocialLogin('www.facebook.com')}>
          Sign in with Facebook</button>
          </div>
        </div>
        
      </section>
    </div>
  </main>
  );
};

export default Login;
