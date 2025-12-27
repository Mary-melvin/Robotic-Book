import React from 'react';
import styles from './CitationDisplay.module.css';

const CitationDisplay = ({ citations }) => {
  if (!citations || citations.length === 0) {
    return (
      <div className={styles.noCitations}>
        No citations available for this response.
      </div>
    );
  }

  return (
    <div className={styles.citationContainer}>
      <h4 className={styles.citationTitle}>Source Citations</h4>
      <ul className={styles.citationList}>
        {citations.map((citation, index) => (
          <li key={index} className={styles.citationItem}>
            <div className={styles.citationHeader}>
              <strong>{citation.chapter_title}</strong>
              <span className={styles.chapterId}>({citation.chapter_id})</span>
            </div>
            <p className={styles.citationContent}>
              "{citation.content.length > 200
                ? citation.content.substring(0, 200) + '...'
                : citation.content}"
            </p>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default CitationDisplay;