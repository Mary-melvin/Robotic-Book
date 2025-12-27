import React, { useState, useEffect } from 'react';
import styles from './LearningBooster.module.css';

const LearningBooster = ({ chapterId, chapterTitle }) => {
  const [booster, setBooster] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (chapterId) {
      fetchBooster();
    }
  }, [chapterId]);

  const fetchBooster = async () => {
    setLoading(true);
    setError(null);

    try {
      // In a real implementation, this would call the backend API
      // For now, we'll simulate the API call
      const response = await simulateAPICall(chapterId);
      setBooster(response);
    } catch (err) {
      setError('Failed to load learning booster');
      console.error('Error fetching learning booster:', err);
    } finally {
      setLoading(false);
    }
  };

  // Simulate API call for demonstration
  const simulateAPICall = async (id) => {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          chapter_id: id,
          chapter_title: chapterTitle || id,
          key_insights: [
            `Key insight about ${chapterTitle || 'this topic'}: Understanding fundamental principles is crucial for practical applications.`,
            `Key insight: The concepts in ${chapterTitle || 'this chapter'} form the foundation for advanced robotics applications.`,
            `Key insight: Practical implementation requires both theoretical knowledge and hands-on experience.`
          ],
          practice_exercises: [
            `Exercise: Apply the concepts from ${chapterTitle || 'this chapter'} to a simple scenario`,
            `Exercise: Compare different approaches discussed in the chapter`,
            `Exercise: Design a basic implementation based on the principles`
          ],
          additional_resources: [
            `Read more about ${chapterTitle || 'these concepts'} in the further reading section`,
            `Explore related research papers on this topic`,
            `Try online simulators or tools related to this chapter`
          ],
          learning_tips: [
            'Take notes while reading to reinforce key concepts',
            'Try to connect new concepts with what you already know',
            'Work through examples step-by-step to understand the principles'
          ],
          common_mistakes: [
            'Confusing similar concepts - pay attention to definitions',
            'Skipping the mathematical foundations - they are important for understanding',
            'Not practicing enough - apply concepts through exercises'
          ],
          next_steps: [
            'Review the summary of this chapter to reinforce key points',
            'Complete the exercises related to these concepts',
            'Move on to the next chapter in the book'
          ]
        });
      }, 800);
    });
  };

  if (loading) {
    return (
      <div className={styles.learningBoosterContainer}>
        <h3 className={styles.learningBoosterTitle}>Learning Booster</h3>
        <div className={styles.loading}>
          <div className={styles.spinner}></div>
          <p>Loading learning booster...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className={styles.learningBoosterContainer}>
        <h3 className={styles.learningBoosterTitle}>Learning Booster</h3>
        <div className={styles.error}>
          <p>{error}</p>
          <button onClick={fetchBooster} className={styles.retryButton}>
            Retry
          </button>
        </div>
      </div>
    );
  }

  if (!booster) {
    return (
      <div className={styles.learningBoosterContainer}>
        <h3 className={styles.learningBoosterTitle}>Learning Booster</h3>
        <div className={styles.noBooster}>
          <p>No learning booster available for this chapter.</p>
        </div>
      </div>
    );
  }

  return (
    <div className={styles.learningBoosterContainer}>
      <h3 className={styles.learningBoosterTitle}>Learning Booster</h3>

      {booster.key_insights && booster.key_insights.length > 0 && (
        <section className={styles.section}>
          <h4 className={styles.sectionTitle}>Key Insights</h4>
          <ul className={styles.list}>
            {booster.key_insights.map((insight, index) => (
              <li key={`insight-${index}`} className={styles.listItem}>
                {insight}
              </li>
            ))}
          </ul>
        </section>
      )}

      {booster.learning_tips && booster.learning_tips.length > 0 && (
        <section className={styles.section}>
          <h4 className={styles.sectionTitle}>Learning Tips</h4>
          <ul className={styles.list}>
            {booster.learning_tips.map((tip, index) => (
              <li key={`tip-${index}`} className={styles.listItem}>
                {tip}
              </li>
            ))}
          </ul>
        </section>
      )}

      {booster.practice_exercises && booster.practice_exercises.length > 0 && (
        <section className={styles.section}>
          <h4 className={styles.sectionTitle}>Practice Exercises</h4>
          <ul className={styles.list}>
            {booster.practice_exercises.map((exercise, index) => (
              <li key={`exercise-${index}`} className={styles.listItem}>
                {exercise}
              </li>
            ))}
          </ul>
        </section>
      )}

      {booster.common_mistakes && booster.common_mistakes.length > 0 && (
        <section className={styles.section}>
          <h4 className={styles.sectionTitle}>Common Mistakes</h4>
          <ul className={styles.list}>
            {booster.common_mistakes.map((mistake, index) => (
              <li key={`mistake-${index}`} className={styles.listItem}>
                {mistake}
              </li>
            ))}
          </ul>
        </section>
      )}

      {booster.next_steps && booster.next_steps.length > 0 && (
        <section className={styles.section}>
          <h4 className={styles.sectionTitle}>Next Steps</h4>
          <ul className={styles.list}>
            {booster.next_steps.map((step, index) => (
              <li key={`step-${index}`} className={styles.listItem}>
                {step}
              </li>
            ))}
          </ul>
        </section>
      )}

      {booster.additional_resources && booster.additional_resources.length > 0 && (
        <section className={styles.section}>
          <h4 className={styles.sectionTitle}>Additional Resources</h4>
          <ul className={styles.list}>
            {booster.additional_resources.map((resource, index) => (
              <li key={`resource-${index}`} className={styles.listItem}>
                {resource}
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
};

export default LearningBooster;