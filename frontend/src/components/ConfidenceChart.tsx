import React from 'react';
import type { DiseaseDetection } from '../types';

interface ConfidenceChartProps {
  detections: DiseaseDetection[];
}

export const ConfidenceChart: React.FC<ConfidenceChartProps> = ({ detections }) => {
  if (detections.length === 0) {
    return (
      <div className="flex h-full flex-col items-center justify-center rounded-2xl border border-slate-100 bg-white p-6 text-center transition-all dark:border-slate-800 dark:bg-slate-900">
        <span className="text-4xl">🎉</span>
        <h4 className="mt-2 font-outfit text-sm font-bold text-slate-800 dark:text-slate-200">No Pathology Detections</h4>
        <p className="text-xs text-slate-400">All scanned teeth show normal structure.</p>
      </div>
    );
  }

  // Define colors based on severity
  const getBarColor = (severity: string) => {
    switch (severity) {
      case 'Severe':
        return 'bg-rose-500';
      case 'Moderate':
        return 'bg-amber-500';
      case 'Mild':
      default:
        return 'bg-sky-500';
    }
  };

  return (
    <div className="flex flex-col rounded-2xl border border-slate-100 bg-white p-6 shadow-md transition-all dark:border-slate-800 dark:bg-slate-900">
      <h3 className="mb-4 text-sm font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
        AI Detection Confidence
      </h3>

      <div className="flex flex-col gap-4">
        {detections.map((det) => (
          <div key={det.id} className="flex flex-col gap-1.5">
            <div className="flex items-center justify-between text-xs">
              <span className="font-semibold text-slate-800 dark:text-slate-200">
                {det.disease_name}
              </span>
              <span className="font-mono font-bold text-slate-600 dark:text-slate-400">
                {(det.confidence * 100).toFixed(0)}% Confidence
              </span>
            </div>
            
            {/* Outer Bar */}
            <div className="h-2 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
              {/* Inner Progress */}
              <div 
                className={`h-full rounded-full transition-all duration-1000 ease-out ${getBarColor(det.severity)}`}
                style={{ width: `${det.confidence * 100}%` }}
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
