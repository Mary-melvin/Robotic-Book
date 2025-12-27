import React, { useState, useEffect } from 'react';
import styles from './Search.module.css';

const Search = () => {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);
  const [isSearching, setIsSearching] = useState(false);

  // In a real implementation, this would connect to a search API
  // For now, we'll simulate search functionality
  const mockSearchResults = [
    { id: 1, title: 'Physical AI Fundamentals', content: 'Introduction to Physical AI concepts', url: '/intro-to-physical-ai' },
    { id: 2, title: 'Humanoid Robotics Basics', content: 'Key components of humanoid robots', url: '/basics-humanoid-robotics' },
    { id: 3, title: 'ROS 2 Architecture', content: 'Understanding ROS 2 fundamentals', url: '/ros2-fundamentals' },
    { id: 4, title: 'Simulation Environments', content: 'Digital twin simulation techniques', url: '/digital-twin-simulation' },
    { id: 5, title: 'Vision-Language Integration', content: 'Vision-Language-Action systems', url: '/vision-language-action' },
    { id: 6, title: 'AI-Robot Pipeline', content: 'Complete AI-robot system integration', url: '/capstone-ai-robot' }
  ];

  const handleSearch = (e) => {
    e.preventDefault();
    if (!query.trim()) {
      setResults([]);
      return;
    }

    setIsSearching(true);

    // Simulate API call delay
    setTimeout(() => {
      const filteredResults = mockSearchResults.filter(result =>
        result.title.toLowerCase().includes(query.toLowerCase()) ||
        result.content.toLowerCase().includes(query.toLowerCase())
      );
      setResults(filteredResults);
      setIsSearching(false);
    }, 300);
  };

  const handleInputChange = (e) => {
    setQuery(e.target.value);
    if (!e.target.value.trim()) {
      setResults([]);
    }
  };

  return (
    <div className={styles.searchContainer}>
      <form onSubmit={handleSearch} className={styles.searchForm}>
        <div className={styles.searchInputContainer}>
          <input
            type="text"
            value={query}
            onChange={handleInputChange}
            placeholder="Search the book..."
            className={styles.searchInput}
          />
          <button type="submit" className={styles.searchButton}>
            Search
          </button>
        </div>
      </form>

      {results.length > 0 && (
        <div className={styles.searchResults}>
          <h3>Search Results</h3>
          <ul className={styles.resultsList}>
            {results.map(result => (
              <li key={result.id} className={styles.resultItem}>
                <a href={result.url} className={styles.resultLink}>
                  <h4>{result.title}</h4>
                  <p>{result.content}</p>
                </a>
              </li>
            ))}
          </ul>
        </div>
      )}

      {isSearching && (
        <div className={styles.searchingIndicator}>
          Searching...
        </div>
      )}
    </div>
  );
};

export default Search;