import React from 'react';
import ChatWidget from '../components/ChatWidget';

// This is the root wrapper for the entire site
// It will add the ChatWidget to every page
export default function Root({children}) {
  return (
    <>
      {children}
      <ChatWidget />
    </>
  );
}