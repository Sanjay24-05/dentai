import React from 'react';
import { Link } from 'react-router-dom';
import { HiHeart } from 'react-icons/hi';

export const Footer: React.FC = () => {
  return (
    <footer className="border-t border-slate-800/70 bg-slate-950 py-6">
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="flex flex-col items-center justify-between gap-3 sm:flex-row">
          {/* Brand */}
          <div className="flex items-center gap-2">
            <span className="flex h-6 w-6 items-center justify-center rounded-md bg-brand-600 text-white">
              <HiHeart className="h-3.5 w-3.5" />
            </span>
            <span className="font-outfit text-sm font-bold text-slate-100">DentAI</span>
          </div>

          {/* Copyright */}
          <p className="text-center text-xs text-slate-400">
            &copy; {new Date().getFullYear()} DentAI — Internship Scaffold · For Clinical & Educational Use
          </p>

          {/* Links */}
          <div className="flex gap-4 text-xs text-slate-400">
            <Link to="/" className="transition-colors hover:text-slate-200">Dashboard</Link>
            <span>·</span>
            <Link to="/about" className="transition-colors hover:text-slate-200">System Specs</Link>
          </div>
        </div>
      </div>
    </footer>
  );
};
