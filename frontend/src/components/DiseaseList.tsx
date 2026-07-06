import React, { useState } from 'react';
import { HiOutlineChevronDown, HiOutlineChevronUp, HiOutlineLightBulb } from 'react-icons/hi';
import type { DiseaseDetection } from '../types';

interface DiseaseListProps {
  detections: DiseaseDetection[];
}

export const DiseaseList: React.FC<DiseaseListProps> = ({ detections }) => {
  const [expandedId, setExpandedId] = useState<string | null>(null);

  const toggleExpand = (id: string) => {
    setExpandedId(expandedId === id ? null : id);
  };

  const getUrgencyStyles = (urgency: string) => {
    switch (urgency) {
      case 'Emergency':
        return 'text-rose-600 bg-rose-50 border-rose-200 dark:text-rose-400 dark:bg-rose-950/20 dark:border-rose-900/30';
      case 'Urgent':
        return 'text-amber-600 bg-amber-50 border-amber-200 dark:text-amber-400 dark:bg-amber-950/20 dark:border-amber-900/30';
      case 'Routine':
      default:
        return 'text-sky-600 bg-sky-50 border-sky-200 dark:text-sky-400 dark:bg-sky-950/20 dark:border-sky-900/30';
    }
  };

  const getSeverityColor = (severity: string) => {
    switch (severity) {
      case 'Severe':
        return 'text-rose-500 bg-rose-500/10';
      case 'Moderate':
        return 'text-amber-500 bg-amber-500/10';
      case 'Mild':
      default:
        return 'text-emerald-500 bg-emerald-500/10';
    }
  };

  if (detections.length === 0) {
    return (
      <div className="rounded-2xl border border-slate-100 bg-white p-6 shadow-md transition-all dark:border-slate-800 dark:bg-slate-900 text-center">
        <p className="text-slate-500 dark:text-slate-400">No clinical conditions identified.</p>
      </div>
    );
  }

  return (
    <div className="flex flex-col gap-4">
      <h3 className="text-lg font-bold text-slate-800 dark:text-slate-100 font-outfit">
        Detected Pathology Details
      </h3>

      <div className="flex flex-col gap-3">
        {detections.map((det) => {
          const isExpanded = expandedId === det.id;
          
          return (
            <div 
              key={det.id}
              className={`rounded-xl border transition-all overflow-hidden bg-white dark:bg-slate-900 ${
                isExpanded 
                  ? 'border-brand-500 ring-2 ring-brand-500/15 dark:border-brand-500/50' 
                  : 'border-slate-100 hover:border-slate-300 dark:border-slate-800 dark:hover:border-slate-700'
              }`}
            >
              {/* Card Header (Always Visible) */}
              <button
                onClick={() => toggleExpand(det.id)}
                className="flex w-full items-center justify-between p-4 text-left focus:outline-none"
              >
                <div className="flex flex-wrap items-center gap-3">
                  <span className="font-outfit text-base font-bold text-slate-800 dark:text-slate-200">
                    {det.disease_name}
                  </span>

                  {/* Tooth Number Badge */}
                  {det.tooth_number && (
                    <span 
                      title={det.tooth_label}
                      className="rounded-md border border-brand-200 bg-brand-50/70 px-2 py-0.5 text-xs font-bold text-brand-600 dark:border-brand-900/30 dark:bg-brand-950/20 dark:text-brand-400 shadow-sm"
                    >
                      Tooth {det.tooth_number}
                    </span>
                  )}
                  
                  {/* Severity Badge */}
                  <span className={`rounded-md px-2 py-0.5 text-xs font-semibold ${getSeverityColor(det.severity)}`}>
                    {det.severity}
                  </span>

                  {/* Urgency Badge */}
                  <span className={`rounded-md border px-2 py-0.5 text-xs font-semibold ${getUrgencyStyles(det.urgency)}`}>
                    {det.urgency} Urgency
                  </span>
                </div>
                
                <div className="flex items-center gap-2">
                  <span className="text-xs text-slate-400">
                    {isExpanded ? 'Collapse' : 'Expand Details'}
                  </span>
                  {isExpanded ? (
                    <HiOutlineChevronUp className="h-5 w-5 text-slate-400" />
                  ) : (
                    <HiOutlineChevronDown className="h-5 w-5 text-slate-400" />
                  )}
                </div>
              </button>

              {/* Collapsible Content */}
              {isExpanded && (
                <div className="border-t border-slate-100 p-4 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-950/20 text-sm flex flex-col gap-4">
                  {/* Tooth Location Header */}
                  {det.tooth_label && (
                    <div>
                      <h4 className="font-bold text-slate-700 dark:text-slate-300 mb-0.5">Location</h4>
                      <p className="text-brand-600 dark:text-brand-400 text-xs font-bold">
                        {det.tooth_label}
                      </p>
                    </div>
                  )}

                  {/* Description */}
                  <div>
                    <h4 className="font-bold text-slate-700 dark:text-slate-300 mb-1">Description</h4>
                    <p className="text-slate-600 dark:text-slate-400 leading-relaxed text-xs">
                      {det.description}
                    </p>
                  </div>

                  {/* Causes & Treatment Grid */}
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div>
                      <h4 className="font-bold text-slate-700 dark:text-slate-300 mb-1">Possible Causes</h4>
                      <p className="text-slate-600 dark:text-slate-400 text-xs">
                        {det.possible_causes}
                      </p>
                    </div>
                    <div>
                      <h4 className="font-bold text-slate-700 dark:text-slate-300 mb-1">Recommended Treatment</h4>
                      <p className="text-slate-600 dark:text-slate-400 text-xs font-semibold">
                        {det.recommended_treatment}
                      </p>
                    </div>
                  </div>

                  {/* Clinical Recommendations Banner */}
                  <div className="rounded-lg bg-white p-3.5 border border-slate-100 dark:bg-slate-900 dark:border-slate-800/60 shadow-sm">
                    <div className="flex items-start gap-2.5">
                      <div className="rounded-md bg-brand-50 p-1.5 text-brand-600 dark:bg-brand-950/50 dark:text-brand-400 shrink-0">
                        <HiOutlineLightBulb className="h-4 w-4" />
                      </div>
                      <div className="text-xs">
                        <span className="font-bold text-slate-700 dark:text-slate-300 block mb-0.5">Lifestyle Care</span>
                        <span className="text-slate-600 dark:text-slate-400 block mb-2">{det.lifestyle_recommendations}</span>
                        
                        <span className="font-bold text-slate-700 dark:text-slate-300 block mb-0.5">Preventive Care</span>
                        <span className="text-slate-600 dark:text-slate-400">{det.preventive_care}</span>
                      </div>
                    </div>
                  </div>
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};
