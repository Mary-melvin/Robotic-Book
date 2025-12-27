import clsx from 'clsx';
import Heading from '@theme/Heading';
import styles from './styles.module.css';

const FeatureList = [
  {
    title: 'Physical AI Focus',
    Svg: require('@site/static/img/features/physical-ai.svg').default,
    description: (
      <>
        Learn how intelligence is embedded into real-world physical systems
        combining perception, control, and action.
      </>
    ),
  },
  {
    title: 'Humanoid Robotics',
    Svg: require('@site/static/img/features/humanoid-robotics.svg').default,
    description: (
      <>
        Explore humanoid robot design, locomotion, manipulation, and
        human–robot interaction.
      </>
    ),
  },
  {
    title: 'RAG-Powered Learning',
    Svg: require('@site/static/img/features/rag-learning.svg').default,
    description: (
      <>
        Ask questions and get precise answers from the book using
        Retrieval-Augmented Generation (RAG).
      </>
    ),
  },
  {
    title: 'AI Perception Systems',
    Svg: require('@site/static/img/features/ai-perception.svg').default,
    description: (
      <>
        Understand vision, speech, sensors, and perception pipelines
        used in intelligent robots.
      </>
    ),
  },
  {
    title: 'Autonomous Decision Making',
    Svg: require('@site/static/img/features/decision-making.svg').default,
    description: (
      <>
        Learn planning, reinforcement learning, and real-time decision
        making for autonomous agents.
      </>
    ),
  },
  {
    title: 'Human-Robot Collaboration',
    Svg: require('@site/static/img/features/human-robot.svg').default,
    description: (
      <>
        Study safe, efficient collaboration between humans and robots
        in real environments.
      </>
    ),
  },
];

function Feature({Svg, title, description}) {
  return (
    <div className={clsx('col col--4')}>
      <div className="text--center">
        <Svg className={styles.featureSvg} role="img" />
      </div>
      <div className="text--center padding-horiz--md">
        <Heading as="h3">{title}</Heading>
        <p>{description}</p>
      </div>
    </div>
  );
}

export default function HomepageFeatures() {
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