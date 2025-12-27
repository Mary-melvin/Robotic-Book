import React from 'react';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './ChapterNavigation.module.css';

const chapters = [
  {
    id: 'intro-to-physical-ai',
    title: 'Introduction to Physical AI',
    path: '/intro-to-physical-ai',
    description: 'Fundamental concepts of Physical AI and its relationship to physical systems'
  },
  {
    id: 'basics-humanoid-robotics',
    title: 'Basics of Humanoid Robotics',
    path: '/basics-humanoid-robotics',
    description: 'Key components and challenges in humanoid robot design'
  },
  {
    id: 'ros2-fundamentals',
    title: 'ROS 2 Fundamentals',
    path: '/ros2-fundamentals',
    description: 'Core concepts of Robot Operating System 2'
  },
  {
    id: 'digital-twin-simulation',
    title: 'Digital Twin Simulation',
    path: '/digital-twin-simulation',
    description: 'Simulation environments for robotics development'
  },
  {
    id: 'vision-language-action',
    title: 'Vision-Language-Action Systems',
    path: '/vision-language-action',
    description: 'Integration of vision, language, and action in robotics'
  },
  {
    id: 'capstone-ai-robot',
    title: 'Capstone: Simple AI-Robot Pipeline',
    path: '/capstone-ai-robot',
    description: 'Complete AI-robot system integration'
  }
];

function ChapterCard({ chapter }) {
  return (
    <div className={styles.chapterCard}>
      <h3>
        <Link to={useBaseUrl(chapter.path)}>
          {chapter.title}
        </Link>
      </h3>
      <p className={styles.description}>{chapter.description}</p>
      <Link to={useBaseUrl(chapter.path)} className={styles.readButton}>
        Read Chapter
      </Link>
    </div>
  );
}

export default function ChapterNavigation() {
  return (
    <div className={styles.chapterGrid}>
      {chapters.map((chapter) => (
        <ChapterCard key={chapter.id} chapter={chapter} />
      ))}
    </div>
  );
}