import React from 'react';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './HeaderNavigation.module.css';

const HeaderNavigation = () => {
  return (
    <header className={styles.header}>
      <div className={styles.headerContainer}>
        <div className={styles.logo}>
          <Link to={useBaseUrl('/')}>
            <h1 className={styles.siteTitle}>Physical AI & Humanoid Robotics</h1>
          </Link>
        </div>

        <nav className={styles.nav}>
          <ul className={styles.navList}>
            <li className={styles.navItem}>
              <Link to={useBaseUrl('/docs/intro-to-physical-ai')} className={styles.navLink}>
                Book
              </Link>
            </li>
            <li className={styles.navItem}>
              <Link to={useBaseUrl('/docs/intro-to-physical-ai')} className={styles.navLink}>
                Chapters
              </Link>
            </li>
            <li className={styles.navItem}>
              <Link to={useBaseUrl('/blog')} className={styles.navLink}>
                Blog
              </Link>
            </li>
            <li className={styles.navItem}>
              <Link to={useBaseUrl('/search')} className={styles.navLink}>
                Search
              </Link>
            </li>
          </ul>
        </nav>
      </div>
    </header>
  );
};

export default HeaderNavigation;