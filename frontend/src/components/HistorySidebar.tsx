import React, { useEffect, useState } from 'react';
import { HiOutlineTrash, HiOutlineCalendar, HiUser } from 'react-icons/hi';
import { apiService } from '../services/api';
import type { HistoryItem } from '../types';

interface HistorySidebarProps {
  onSelectItem: (id: string) => void;
  selectedId?: string;
  refreshTrigger: number; // Increment to force refresh
}

export const HistorySidebar: React.FC<HistorySidebarProps> = ({
  onSelectItem,
  selectedId,
  refreshTrigger,
}) => {
  const [historyList, setHistoryList] = useState<HistoryItem[]>([]);
  const [loading, setLoading] = useState<boolean>(true);

  const loadHistory = async () => {
    setLoading(true);
    try {
      const data = await apiService.getHistory();
      setHistoryList(data);
    } catch (err) {
      console.error('Failed to load history list:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadHistory();
  }, [refreshTrigger]);

  const handleDelete = async (e: React.MouseEvent, id: string) => {
    e.stopPropagation(); // Avoid selecting the item when deleting
    if (!window.confirm('Are you sure you want to delete this diagnostic record from local history?')) {
      return;
    }
    
    try {
      await apiService.deleteHistoryItem(id);
      // Remove from state or refresh
      setHistoryList(prev => prev.filter(item => item.id !== id));
      if (selectedId === id) {
        // If we deleted the active item, let the parent know
        onSelectItem('');
      }
    } catch (err) {
      alert('Failed to delete history item.');
    }
  };

  const getScoreColor = (score: number) => {
    if (score >= 80) return 'text-emerald-600 bg-emerald-50 dark:text-emerald-400 dark:bg-emerald-950/20';
    if (score >= 50) return 'text-amber-600 bg-amber-50 dark:text-amber-400 dark:bg-amber-950/20';
    return 'text-rose-600 bg-rose-50 dark:text-rose-400 dark:bg-rose-950/20';
  };

  return (
    <div className="flex h-full flex-col rounded-2xl border border-slate-800/70 bg-slate-900/80 p-4 shadow-lg shadow-slate-950/25 backdrop-blur-sm transition-all">
      <h3 className="mb-4 font-outfit text-lg font-bold text-slate-100">
        Diagnostic History
      </h3>

      {loading ? (
        <div className="flex flex-1 items-center justify-center p-4">
          <div className="h-6 w-6 animate-spin rounded-full border-2 border-brand-500 border-t-transparent" />
        </div>
      ) : historyList.length === 0 ? (
        <div className="flex flex-1 items-center justify-center p-6 text-center text-sm text-slate-400">
          No history available. Upload an X-ray to start.
        </div>
      ) : (
        <div className="flex max-h-[calc(100vh-12rem)] flex-col gap-2 overflow-y-auto pr-1 lg:max-h-[calc(100vh-13rem)]">
          {historyList.map((item) => {
            const isSelected = item.id === selectedId;
            return (
              <div
                key={item.id}
                onClick={() => onSelectItem(item.id)}
                className={`relative flex cursor-pointer items-center justify-between gap-2.5 rounded-xl border p-3 transition-all ${
                  isSelected
                    ? 'border-brand-500 bg-brand-500/10'
                    : 'border-slate-800 bg-slate-950/40 hover:border-slate-700 hover:bg-slate-950/70'
                }`}
              >
                <div className="flex flex-col gap-1 w-full min-w-0">
                  {/* Patient Name */}
                  <div className="flex items-center gap-1.5 text-sm font-bold text-slate-100">
                    <HiUser className="h-3.5 w-3.5 shrink-0 text-slate-400" />
                    <span className="truncate">{item.patient_name}</span>
                  </div>

                  {/* Date */}
                  <div className="flex items-center gap-1 text-xs text-slate-400">
                    <HiOutlineCalendar className="h-3.5 w-3.5 shrink-0" />
                    <span>{item.date.split(' ')[0]}</span> {/* Show only date part */}
                  </div>

                  {/* Badges */}
                  <div className="flex items-center gap-1.5 mt-1">
                    <span className={`rounded-md px-1.5 py-0.5 text-[10px] font-bold ${getScoreColor(item.health_score)}`}>
                      Score: {item.health_score}
                    </span>
                    <span className="text-[10px] font-semibold text-slate-400">
                      {item.detection_count} {item.detection_count === 1 ? 'detection' : 'detections'}
                    </span>
                  </div>
                </div>

                {/* Delete Button */}
                <button
                  onClick={(e) => handleDelete(e, item.id)}
                  title="Delete record"
                  className="flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-slate-800/60 text-slate-400 transition-colors hover:bg-rose-500/10 hover:text-rose-400"
                >
                  <HiOutlineTrash className="h-4 w-4" />
                </button>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};
