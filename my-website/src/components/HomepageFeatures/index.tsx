import React from 'react';
import clsx from 'clsx';
import styles from './HomepageFeatures.module.css';

type FeatureItem = {
  title: string;
  image: string;
  description: JSX.Element;
};

const FeatureList: FeatureItem[] = [
  {
    title: 'Physical AI Focus',
    image: '/img/features/physical-ai.svg',
    description: (
      <>
        Learn how intelligence is embedded into real-world physical systems
        combining perception, control, and action.
      </>
    ),
  },
  {
    title: 'Humanoid Robotics',
    image: '/img/features/humanoid-robotics.svg',
    description: (
      <>
        Explore humanoid robot design, locomotion, manipulation, and
        human–robot interaction.
      </>
    ),
  },
  {
    title: 'RAG-Powered Learning',
    image: '/img/features/rag-learning.svg',
    description: (
      <>
        Ask questions and get precise answers from the book using
        Retrieval-Augmented Generation (RAG).
      </>
    ),
  },
  {
    title: 'AI Perception Systems',
    image: '/img/features/ai-perception.svg',
    description: (
      <>
        Understand vision, speech, sensors, and perception pipelines
        used in intelligent robots.
      </>
    ),
  },
  {
    title: 'Autonomous Decision Making',
    image: '/img/features/decision-making.svg',
    description: (
      <>
        Learn planning, reinforcement learning, and real-time decision
        making for autonomous agents.
      </>
    ),
  },
  {
    title: 'Human-Robot Collaboration',
    image: '/img/features/human-robot.svg',
    description: (
      <>
        Study safe, efficient collaboration between humans and robots
        in real environments.
      </>
    ),
  },
];

function Feature({ title, image, description }: FeatureItem) {
  return (
    <div className={clsx('col col--4')}>
      <div className="text--center">
        <img className={styles.featureImage} src={image} alt={title} />
      </div>
      <div className="text--center padding-horiz--md">
        <h3>{title}</h3>
        <p>{description}</p>
      </div>
    </div>
  );
}

export default function HomepageFeatures(): JSX.Element {
  return (
    <section className={styles.features}>
      <div className="container">
        <div className="row">
          {FeatureList.map((props, idx) => (
            <Feature key={idx} {...props} />
          ))}
        </div>
      </div>
    </section>
  );
}