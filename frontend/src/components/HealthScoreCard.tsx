import React from 'react';

interface HealthScoreCardProps {
  score: number;
}

export const HealthScoreCard: React.FC<HealthScoreCardProps> = ({ score }) => {
  // SVG radial geometry settings
  const radius = 60;
  const strokeWidth = 10;
  const normalizedRadius = radius - strokeWidth * 2;
  const circumference = normalizedRadius * 2 * Math.PI;
  const strokeDashoffset = circumference - (score / 100) * circumference;

  // Score labeling colors
  let scoreColorClass = 'text-emerald-500';
  let scoreBgClass = 'stroke-emerald-500';
  let feedbackText = 'Excellent Condition';
  let feedbackDesc = 'No urgent intervention required. Practice preventative care.';

  if (score < 50) {
    scoreColorClass = 'text-rose-500';
    scoreBgClass = 'stroke-rose-500';
    feedbackText = 'Requires Immediate Care';
    feedbackDesc = 'Multiple severe pathologies detected. Schedule professional treatment.';
  } else if (score < 80) {
    scoreColorClass = 'text-amber-500';
    scoreBgClass = 'stroke-amber-500';
    feedbackText = 'Moderate Concerns';
    feedbackDesc = 'Some pathologies identified. Routine scaling and therapy advised.';
  } else if (score < 90) {
    scoreColorClass = 'text-sky-500';
    scoreBgClass = 'stroke-sky-500';
    feedbackText = 'Good Oral Status';
    feedbackDesc = 'Minor dental issues found. Follow normal dental advice.';
  }

  return (
    <div className="flex flex-col items-center justify-center rounded-2xl border border-slate-100 bg-white p-6 shadow-md transition-all dark:border-slate-800 dark:bg-slate-900">
      <h3 className="mb-4 self-start text-sm font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
        Oral Health Score
      </h3>

      <div className="relative mb-4 flex items-center justify-center">
        {/* Radial SVG Progress */}
        <svg height={radius * 2} width={radius * 2} className="-rotate-90 transform">
          <circle
            stroke="rgba(226, 232, 240, 0.4)"
            fill="transparent"
            strokeWidth={strokeWidth}
            r={normalizedRadius}
            cx={radius}
            cy={radius}
          />
          <circle
            className={`transition-all duration-1000 ease-out ${scoreBgClass}`}
            fill="transparent"
            strokeWidth={strokeWidth}
            strokeDasharray={circumference + ' ' + circumference}
            style={{ strokeDashoffset }}
            strokeLinecap="round"
            r={normalizedRadius}
            cx={radius}
            cy={radius}
          />
        </svg>

        {/* Floating Centered Text */}
        <div className="absolute flex flex-col items-center">
          <span className="text-3xl font-extrabold tracking-tight text-slate-800 dark:text-slate-100 font-outfit">
            {score}
          </span>
          <span className="text-[10px] font-bold text-slate-400 uppercase">Score</span>
        </div>
      </div>

      <div className="text-center">
        <h4 className={`text-lg font-bold ${scoreColorClass} mb-1 font-outfit`}>
          {feedbackText}
        </h4>
        <p className="text-xs leading-relaxed text-slate-500 dark:text-slate-400">
          {feedbackDesc}
        </p>
      </div>
    </div>
  );
};
