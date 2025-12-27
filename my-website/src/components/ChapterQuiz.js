import React, { useState, useEffect } from 'react';
import styles from './ChapterQuiz.module.css';

const ChapterQuiz = ({ chapterId, chapterTitle }) => {
  const [questions, setQuestions] = useState([]);
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [selectedAnswers, setSelectedAnswers] = useState({});
  const [showResults, setShowResults] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (chapterId) {
      fetchQuiz();
    }
  }, [chapterId]);

  const fetchQuiz = async () => {
    setLoading(true);
    setError(null);

    try {
      // In a real implementation, this would call the backend API
      // For now, we'll simulate the API call
      const response = await simulateAPICall(chapterId);
      setQuestions(response.questions);
      setSelectedAnswers({});
      setCurrentQuestion(0);
      setShowResults(false);
    } catch (err) {
      setError('Failed to load quiz');
      console.error('Error fetching quiz:', err);
    } finally {
      setLoading(false);
    }
  };

  // Simulate API call for demonstration
  const simulateAPICall = async (id) => {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          questions: [
            {
              id: 1,
              question: `What is a key concept in ${chapterTitle || 'this chapter'}?`,
              options: ['Option A', 'Option B', 'Option C', 'Option D'],
              correct_answer: 'Option A'
            },
            {
              id: 2,
              question: `Which of the following relates to ${chapterTitle || 'the topic'}?`,
              options: ['Choice 1', 'Choice 2', 'Choice 3', 'Choice 4'],
              correct_answer: 'Choice 2'
            },
            {
              id: 3,
              question: `What is the main objective of ${chapterTitle || 'this chapter'}?`,
              options: ['Objective 1', 'Objective 2', 'Objective 3', 'Objective 4'],
              correct_answer: 'Objective 1'
            }
          ]
        });
      }, 800);
    });
  };

  const handleAnswerSelect = (questionId, option) => {
    setSelectedAnswers({
      ...selectedAnswers,
      [questionId]: option
    });
  };

  const handleNextQuestion = () => {
    if (currentQuestion < questions.length - 1) {
      setCurrentQuestion(currentQuestion + 1);
    }
  };

  const handlePreviousQuestion = () => {
    if (currentQuestion > 0) {
      setCurrentQuestion(currentQuestion - 1);
    }
  };

  const handleShowResults = () => {
    setShowResults(true);
  };

  const handleRetakeQuiz = () => {
    setSelectedAnswers({});
    setCurrentQuestion(0);
    setShowResults(false);
  };

  const calculateScore = () => {
    if (questions.length === 0) return 0;

    let correct = 0;
    questions.forEach(q => {
      if (selectedAnswers[q.id] === q.correct_answer) {
        correct++;
      }
    });

    return Math.round((correct / questions.length) * 100);
  };

  if (loading) {
    return (
      <div className={styles.quizContainer}>
        <h3 className={styles.quizTitle}>Chapter Quiz</h3>
        <div className={styles.loading}>
          <div className={styles.spinner}></div>
          <p>Loading quiz...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className={styles.quizContainer}>
        <h3 className={styles.quizTitle}>Chapter Quiz</h3>
        <div className={styles.error}>
          <p>{error}</p>
          <button onClick={fetchQuiz} className={styles.retryButton}>
            Retry
          </button>
        </div>
      </div>
    );
  }

  if (!questions || questions.length === 0) {
    return (
      <div className={styles.quizContainer}>
        <h3 className={styles.quizTitle}>Chapter Quiz</h3>
        <div className={styles.noQuiz}>
          <p>No quiz available for this chapter.</p>
        </div>
      </div>
    );
  }

  if (showResults) {
    const score = calculateScore();
    return (
      <div className={styles.quizContainer}>
        <h3 className={styles.quizTitle}>Quiz Results</h3>
        <div className={styles.results}>
          <h4>Your Score: {score}%</h4>
          <div className={styles.resultsDetail}>
            {questions.map((q, index) => (
              <div key={q.id} className={styles.questionResult}>
                <p><strong>Q{index + 1}:</strong> {q.question}</p>
                <p className={styles.yourAnswer}>
                  Your answer: <span className={selectedAnswers[q.id] === q.correct_answer ? styles.correct : styles.incorrect}>
                    {selectedAnswers[q.id] || 'Not answered'}
                  </span>
                </p>
                <p className={styles.correctAnswer}>
                  Correct answer: <span className={styles.correct}>{q.correct_answer}</span>
                </p>
              </div>
            ))}
          </div>
          <button onClick={handleRetakeQuiz} className={styles.retakButton}>
            Retake Quiz
          </button>
        </div>
      </div>
    );
  }

  const currentQ = questions[currentQuestion];
  const totalQuestions = questions.length;

  return (
    <div className={styles.quizContainer}>
      <h3 className={styles.quizTitle}>Chapter Quiz</h3>
      <div className={styles.progress}>
        Question {currentQuestion + 1} of {totalQuestions}
      </div>

      <div className={styles.question}>
        <h4>{currentQ.question}</h4>
        <div className={styles.options}>
          {currentQ.options.map((option, index) => (
            <div key={index} className={styles.option}>
              <label className={styles.optionLabel}>
                <input
                  type="radio"
                  name={`question-${currentQ.id}`}
                  value={option}
                  checked={selectedAnswers[currentQ.id] === option}
                  onChange={() => handleAnswerSelect(currentQ.id, option)}
                  className={styles.optionInput}
                />
                <span className={styles.optionText}>{option}</span>
              </label>
            </div>
          ))}
        </div>
      </div>

      <div className={styles.navigation}>
        <button
          onClick={handlePreviousQuestion}
          disabled={currentQuestion === 0}
          className={styles.navButton}
        >
          Previous
        </button>

        {currentQuestion < totalQuestions - 1 ? (
          <button
            onClick={handleNextQuestion}
            className={styles.navButton}
          >
            Next
          </button>
        ) : (
          <button
            onClick={handleShowResults}
            className={styles.submitButton}
          >
            Submit Quiz
          </button>
        )}
      </div>
    </div>
  );
};

export default ChapterQuiz;