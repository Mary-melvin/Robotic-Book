import React, { useState, useEffect } from 'react';
import styles from './SelectToAsk.module.css';

const SelectToAsk = () => {
  const [selectedText, setSelectedText] = useState('');
  const [showPopup, setShowPopup] = useState(false);
  const [position, setPosition] = useState({ x: 0, y: 0 });

  useEffect(() => {
    const handleSelection = () => {
      const selection = window.getSelection();
      const text = selection.toString().trim();

      if (text) {
        const range = selection.getRangeAt(0);
        const rect = range.getBoundingClientRect();

        setSelectedText(text);
        setPosition({
          x: rect.left + window.scrollX,
          y: rect.top + window.scrollY - 40 // Position above the selection
        });
        setShowPopup(true);
      } else {
        setShowPopup(false);
      }
    };

    document.addEventListener('mouseup', handleSelection);
    return () => {
      document.removeEventListener('mouseup', handleSelection);
    };
  }, []);

  const handleAskAI = async () => {
    if (!selectedText) return;

    // In a real implementation, this would call the backend API
    // For now, we'll just log the selected text
    console.log('Asking AI about:', selectedText);

    // Show a temporary message
    alert(`Asking AI about: "${selectedText}"\n\nIn a real implementation, this would send the selected text to the RAG chatbot API.`);

    // Clear selection
    window.getSelection().removeAllRanges();
    setShowPopup(false);
  };

  if (!showPopup || !selectedText) {
    return null;
  }

  return (
    <div
      className={styles.selectToAskPopup}
      style={{ left: position.x, top: position.y }}
    >
      <button
        className={styles.askButton}
        onClick={handleAskAI}
      >
        Ask AI
      </button>
    </div>
  );
};

export default SelectToAsk;