import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { fetchProfile } from '../js/auth';
import Navbar from '../components/Navbar';
import GameCard from '../components/GameCard';
import '../styles/dashboard.css';

const games = [
  { id: 1, title: 'Shadow Strike', genre: 'Tactical FPS', players: '1v1 ranked' },
  { id: 2, title: 'Fortress Siege', genre: 'Team Objective', players: '5v5 stable' },
  { id: 3, title: 'Velocity Runner', genre: 'Speed Run', players: '1-4 bots' }
];

const Dashboard = () => {
  const navigate = useNavigate();
  const [profile, setProfile] = useState(null);
  const storedEmail = localStorage.getItem('authEmail');

  const logout = () => {
    localStorage.removeItem('authEmail');
    localStorage.removeItem('authUsername');
    navigate('/login');
  };

  useEffect(() => {
    if (!storedEmail) {
      navigate('/login');
      return;
    }

    const loadProfile = async () => {
      try {
        const result = await fetchProfile(storedEmail);
        if (result.success) {
          setProfile(result.user);
        }
      } catch (err) {
        console.error(err);
      }
    };

    loadProfile();
  }, [storedEmail, navigate]);

  return (
    <div className="dashboard-page">
      <Navbar onLogout={logout} username={profile?.username || localStorage.getItem('authUsername')} />
      <section className="dashboard-hero">
        <h2>Welcome back, {profile?.username || 'Champion'}!</h2>
        <p>Choose your next mission in the secure FPS arena.</p>
      </section>

      <section className="game-grid">
        {games.map((game) => (
          <GameCard key={game.id} title={game.title} genre={game.genre} players={game.players} />
        ))}
      </section>

      <section className="incident-panel">
        <h3>Latest updates</h3>
        <ul>
          <li>Secure matchmaking deployed with anti-cheat integrity check.</li>
          <li>PVP ladders updated to include low-latency servers.</li>
          <li>New light theme for dashboard interface released.</li>
        </ul>
      </section>
    </div>
  );
};

export default Dashboard;
