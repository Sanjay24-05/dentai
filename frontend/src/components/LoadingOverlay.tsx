import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { HiHeart } from 'react-icons/hi';

interface LoadingOverlayProps {
  isVisible: boolean;
}

const SCANNING_PHASES = [
  'Uploading radiographic image...',
  'Standardizing grayscale scan contrast...',
  'Running YOLOv8 pathological segmentation...',
  'Localizing caries and abscess areas...',
  'Analyzing dental bone level and gum ratios...',
  'Compiling diagnostic scores & recommendations...',
  'Rendering hospital-grade PDF report...'
];

export const LoadingOverlay: React.FC<LoadingOverlayProps> = ({ isVisible }) => {
  const [phaseIndex, setPhaseIndex] = useState<number>(0);

  useEffect(() => {
    if (!isVisible) {
      setPhaseIndex(0);
      return;
    }

    const interval = setInterval(() => {
      setPhaseIndex((prev) => (prev + 1) % SCANNING_PHASES.length);
    }, 2000);

    return () => clearInterval(interval);
  }, [isVisible]);

  return (
    <AnimatePresence>
      {isVisible && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          className="fixed inset-0 z-50 flex flex-col items-center justify-center bg-slate-900/85 backdrop-blur-md"
        >
          <div className="flex flex-col items-center text-center p-6 max-w-sm">
            {/* Holographic scanning target frame */}
            <div className="relative mb-6 h-36 w-36 overflow-hidden rounded-2xl border-2 border-brand-500 bg-slate-950 p-2 shadow-2xl shadow-brand-500/20">
              {/* Corner brackets */}
              <div className="absolute top-1.5 left-1.5 h-3 w-3 border-t-2 border-l-2 border-brand-400" />
              <div className="absolute top-1.5 right-1.5 h-3 w-3 border-t-2 border-r-2 border-brand-400" />
              <div className="absolute bottom-1.5 left-1.5 h-3 w-3 border-b-2 border-l-2 border-brand-400" />
              <div className="absolute bottom-1.5 right-1.5 h-3 w-3 border-b-2 border-r-2 border-brand-400" />

              {/* Central scanning heart symbol */}
              <div className="flex h-full w-full items-center justify-center">
                <HiHeart className="h-10 w-10 text-brand-500 animate-pulse" />
              </div>

              {/* Vertical or Horizontal Laser Scan Beam line */}
              <motion.div
                animate={{ top: ['0%', '100%', '0%'] }}
                transition={{ repeat: Infinity, duration: 2.2, ease: 'easeInOut' }}
                className="absolute left-0 w-full h-0.5 bg-brand-400 shadow-[0_0_10px_#0ea5e9] opacity-80"
              />
            </div>

            {/* Glowing Text */}
            <h3 className="font-outfit text-xl font-extrabold tracking-tight text-white mb-2 text-glow-blue">
              Analyzing Radiograph
            </h3>

            {/* Cycling Loading Phase Messages */}
            <div className="h-6 overflow-hidden">
              <motion.p
                key={phaseIndex}
                initial={{ y: 20, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                exit={{ y: -20, opacity: 0 }}
                transition={{ duration: 0.3 }}
                className="text-sm font-medium text-slate-400"
              >
                {SCANNING_PHASES[phaseIndex]}
              </motion.p>
            </div>

            {/* Simple progress bar simulator */}
            <div className="mt-6 h-1 w-48 rounded-full bg-slate-800 overflow-hidden">
              <motion.div
                initial={{ width: '0%' }}
                animate={{ width: '100%' }}
                transition={{ duration: 14, ease: 'linear' }}
                className="h-full bg-brand-500"
              />
            </div>
          </div>
        </motion.div>
      )}
    </AnimatePresence>
  );
};
