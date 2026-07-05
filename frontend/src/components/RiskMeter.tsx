import React from 'react';
import { HiExclamationCircle, HiShieldCheck } from 'react-icons/hi';

interface RiskMeterProps {
  riskLevel: 'Low' | 'Moderate' | 'High';
  severity: 'Mild' | 'Moderate' | 'Severe';
}

export const RiskMeter: React.FC<RiskMeterProps> = ({ riskLevel, severity }) => {
  // Configs based on Risk Level
  const riskConfigs = {
    Low: {
      color: 'bg-emerald-500',
      textColor: 'text-emerald-500 border-emerald-200 dark:border-emerald-900 bg-emerald-50 dark:bg-emerald-950/20',
      icon: <HiShieldCheck className="h-5 w-5 text-emerald-500" />,
      markerPercent: '15%',
    },
    Moderate: {
      color: 'bg-amber-500',
      textColor: 'text-amber-500 border-amber-200 dark:border-amber-900 bg-amber-50 dark:bg-amber-950/20',
      icon: <HiExclamationCircle className="h-5 w-5 text-amber-500" />,
      markerPercent: '50%',
    },
    High: {
      color: 'bg-rose-500',
      textColor: 'text-rose-500 border-rose-200 dark:border-rose-900 bg-rose-50 dark:bg-rose-950/20',
      icon: <HiExclamationCircle className="h-5 w-5 text-rose-500" />,
      markerPercent: '85%',
    },
  };

  const severityConfigs = {
    Mild: 'text-sky-500 border-sky-200 dark:border-sky-900 bg-sky-50 dark:bg-sky-950/20',
    Moderate: 'text-amber-500 border-amber-200 dark:border-amber-900 bg-amber-50 dark:bg-amber-950/20',
    Severe: 'text-rose-500 border-rose-200 dark:border-rose-900 bg-rose-50 dark:bg-rose-950/20',
  };

  const currentRisk = riskConfigs[riskLevel] || riskConfigs.Low;
  const currentSeverityStyle = severityConfigs[severity] || severityConfigs.Mild;

  return (
    <div className="flex flex-col gap-6 rounded-2xl border border-slate-100 bg-white p-6 shadow-md transition-all dark:border-slate-800 dark:bg-slate-900">
      <div>
        <h3 className="mb-4 text-sm font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
          Risk & Pathology Metrics
        </h3>
        
        {/* Risk Badges */}
        <div className="grid grid-cols-2 gap-4">
          {/* Risk Level Badge */}
          <div className={`flex flex-col items-center justify-center rounded-xl border p-3.5 text-center ${currentRisk.textColor}`}>
            <div className="mb-1 flex items-center gap-1">
              {currentRisk.icon}
              <span className="text-[10px] font-bold uppercase tracking-wide">Risk Level</span>
            </div>
            <span className="font-outfit text-lg font-bold">{riskLevel}</span>
          </div>

          {/* Severity Badge */}
          <div className={`flex flex-col items-center justify-center rounded-xl border p-3.5 text-center ${currentSeverityStyle}`}>
            <div className="mb-1 flex items-center gap-1">
              <HiExclamationCircle className="h-5 w-5" />
              <span className="text-[10px] font-bold uppercase tracking-wide">Pathology Severity</span>
            </div>
            <span className="font-outfit text-lg font-bold">{severity}</span>
          </div>
        </div>
      </div>

      {/* Risk Gauge Meter Bar */}
      <div>
        <div className="mb-2 flex items-center justify-between text-xs font-semibold text-slate-500 dark:text-slate-400">
          <span>Low Risk</span>
          <span>Moderate</span>
          <span>High Risk</span>
        </div>
        
        {/* Track */}
        <div className="relative h-3 w-full rounded-full bg-gradient-to-r from-emerald-400 via-amber-400 to-rose-500">
          {/* Pointer Marker */}
          <div 
            className="absolute top-1/2 -mt-2.5 h-5 w-5 -translate-x-1/2 rounded-full border-4 border-white bg-slate-900 shadow-md transition-all duration-700 dark:border-slate-950 dark:bg-slate-50"
            style={{ left: currentRisk.markerPercent }}
          />
        </div>
      </div>
    </div>
  );
};
