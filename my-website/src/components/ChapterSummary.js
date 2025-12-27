import React, { useState, useEffect } from 'react';
import styles from './ChapterSummary.module.css';

const ChapterSummary = ({ chapterId, chapterTitle }) => {
  const [summary, setSummary] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (chapterId) {
      fetchSummary();
    }
  }, [chapterId]);

  const fetchSummary = async () => {
    setLoading(true);
    setError(null);

    try {
      // In a real implementation, this would call the backend API
      // For now, we'll simulate the API call
      const response = await simulateAPICall(chapterId);
      setSummary(response.summary);
    } catch (err) {
      setError('Failed to load summary');
      console.error('Error fetching summary:', err);
    } finally {
      setLoading(false);
    }
  };

  // Simulate API call for demonstration
  const simulateAPICall = async (id) => {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          summary: `This is a generated summary for the chapter "${chapterTitle || id}". The summary highlights key concepts, learning objectives, and important takeaways from the chapter. It provides a concise overview that helps reinforce the main points covered in the content.`
        });
      }, 800);
    });
  };

  return (
    <div className={styles.summaryContainer}>
      <h3 className={styles.summaryTitle}>Chapter Summary</h3>

      {loading && (
        <div className={styles.loading}>
          <div className={styles.spinner}></div>
          <p>Generating summary...</p>
        </div>
      )}

      {error && (
        <div className={styles.error}>
          <p>{error}</p>
          <button onClick={fetchSummary} className={styles.retryButton}>
            Retry
          </button>
        </div>
      )}

      {!loading && !error && summary && (
        <div className={styles.summaryContent}>
          <p>{summary}</p>
        </div>
      )}

      {!loading && !error && !summary && (
        <div className={styles.noSummary}>
          <p>No summary available for this chapter.</p>
        </div>
      )}
    </div>
  );
};

export default ChapterSummary;