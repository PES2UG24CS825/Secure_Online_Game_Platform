import React from 'react';
import { Link } from 'react-router-dom';
import '../styles/dashboard.css';

const Navbar = ({ username, onLogout }) => (
  <header className="navbar">
    <div className="nav-left">
      <h1>Secure FPS</h1>
      <span className="tag">Light mode</span>
    </div>
    <div className="nav-right">
      <p className="user-badge">{username ?? 'Guest'}</p>
      <Link to="/" className="btn" onClick={onLogout}>
        Logout
      </Link>
    </div>
  </header>
);

export default Navbar;
