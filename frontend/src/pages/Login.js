import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { login } from '../js/auth';
import '../styles/login.css';

const Login = () => {
  const navigate = useNavigate();

  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError('');

    try {
      const data = await login({ email, password });

      if (data.mfa_required) {
        navigate("/mfa", { state: { email: data.email } });
      } else {
        setError("Login failed");
      }

    } catch (err) {
      setError("Server error");
    }
  };

  return (
    <main className="auth-layout">
      <div className="auth-split">

        <aside className="auth-left" />

        <section className="auth-right">
          <div className="auth-card">

            <h1>Welcome back!</h1>
            <p>Sign in to access your secure FPS dashboard.</p>

            <form onSubmit={handleSubmit}>

              <label>
                Email
                <input
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  required
                />
              </label>

              <label>
                Password
                <input
                  type="password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  required
                  minLength={6}
                />
              </label>

              <button type="submit">Login</button>

              {status && <p className="success-message">{status}</p>}
              {error && <p className="error-message">{error}</p>}

            </form>

            <p className="link-row">
              New player? <Link to="/signup">Create your account</Link>
            </p>
          </div>
        </section>
      </div>
    </main>
  );
};

export default Login;