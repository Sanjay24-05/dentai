import React, { useEffect, useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { HiHeart } from 'react-icons/hi';
import { apiService } from '../services/api';
import type { ModelInfoResponse } from '../types';

export const Navbar: React.FC = () => {
  const location = useLocation();
  const [modelInfo, setModelInfo] = useState<ModelInfoResponse | null>(null);

  useEffect(() => {
    apiService.getModelInfo()
      .then(info => setModelInfo(info))
      .catch(() => {
        setModelInfo({
          model_name: 'DentAI YOLOv8',
          yolo_model_loaded: false,
          model_path: 'N/A',
          status: 'Backend unreachable',
          supported_diseases: [],
        });
      });
  }, [location]);

  const isActive = (path: string) => location.pathname === path;

  return (
    <nav className="glass-nav sticky top-0 z-40 w-full">
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="flex h-16 items-center justify-between">

          {/* Logo */}
          <Link
            to="/"
            className="flex items-center gap-2.5 font-outfit text-xl font-bold tracking-tight text-brand-400"
          >
            <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-brand-600 text-white shadow-md shadow-brand-500/25">
              <HiHeart className="h-4.5 w-4.5" />
            </span>
            Dent<span className="text-slate-100">AI</span>
          </Link>

          {/* Navigation Links */}
          <div className="flex items-center gap-1">
            <Link
              to="/"
              className={`rounded-lg px-4 py-2 text-sm font-medium transition-colors ${
                isActive('/')
                  ? 'bg-brand-500/15 text-brand-300'
                  : 'text-slate-300 hover:bg-slate-900/80 hover:text-white'
              }`}
            >
              Dashboard
            </Link>
            <Link
              to="/about"
              className={`rounded-lg px-4 py-2 text-sm font-medium transition-colors ${
                isActive('/about')
                  ? 'bg-brand-500/15 text-brand-300'
                  : 'text-slate-300 hover:bg-slate-900/80 hover:text-white'
              }`}
            >
              System Specs
            </Link>
          </div>

          {/* Model Status Pill */}
          {modelInfo && (
            <div
              title={`${modelInfo.status}\nPath: ${modelInfo.model_path}`}
              className={`flex items-center gap-2 rounded-full border px-3.5 py-1.5 text-xs font-semibold ${
                modelInfo.yolo_model_loaded
                  ? 'border-emerald-400/30 bg-emerald-500/10 text-emerald-300'
                  : 'border-amber-400/30 bg-amber-500/10 text-amber-300'
              }`}
            >
              <span
                className={`h-2 w-2 rounded-full ${
                  modelInfo.yolo_model_loaded ? 'animate-pulse bg-emerald-500' : 'bg-amber-500'
                }`}
              />
              <span className="hidden sm:inline">Model:</span>
              <span>{modelInfo.yolo_model_loaded ? 'YOLOv8 Active' : 'Demo Mode'}</span>
            </div>
          )}
        </div>
      </div>
    </nav>
  );
};
