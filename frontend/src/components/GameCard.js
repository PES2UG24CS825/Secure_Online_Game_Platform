import React from 'react';
import '../styles/dashboard.css';

const GameCard = ({ title, genre, players }) => (
  <article className="game-card">
    <h4>{title}</h4>
    <p>{genre}</p>
    <small>{players}</small>
    <button className="play-btn">PLAY</button>
  </article>
);

export default GameCard;
