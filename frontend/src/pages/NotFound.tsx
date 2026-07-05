import React from 'react';
import { Link } from 'react-router-dom';
import { HiHome } from 'react-icons/hi';

export const NotFound: React.FC = () => {
  return (
    <div className="flex h-[60vh] flex-col items-center justify-center text-center p-6">
      <span className="text-7xl font-extrabold text-brand-600 dark:text-brand-500 font-outfit tracking-tight animate-bounce">
        404
      </span>
      <h2 className="mt-4 font-outfit text-2xl font-bold text-slate-800 dark:text-slate-200">
        Page Not Found
      </h2>
      <p className="mt-2 text-sm text-slate-500 dark:text-slate-400 max-w-sm">
        The diagnostic page you are looking for does not exist or has been archived.
      </p>

      <Link
        to="/"
        className="mt-6 flex items-center gap-1.5 rounded-xl bg-brand-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-brand-700 transition-colors shadow-md shadow-brand-500/20 dark:bg-brand-500 dark:hover:bg-brand-600 dark:shadow-none"
      >
        <HiHome className="h-4.5 w-4.5" />
        Return Dashboard
      </Link>
    </div>
  );
};
