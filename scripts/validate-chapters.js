#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

// Define the required sections for each chapter
const requiredSections = [
  '## Learning Objectives',
  '## Introduction',
  '## Key Concepts',
  '## Practical Example',
  '## Summary',
  '## Further Reading'
];

// Path to the docs directory
const docsDir = path.join(__dirname, '../my-website/docs');

// Get all chapter directories
const chapterDirs = fs.readdirSync(docsDir).filter(item => {
  return fs.statSync(path.join(docsDir, item)).isDirectory();
});

console.log('Validating chapter structure...\n');

let allValid = true;

// Validate each chapter
for (const chapterDir of chapterDirs) {
  const chapterPath = path.join(docsDir, chapterDir, 'index.md');

  if (fs.existsSync(chapterPath)) {
    const content = fs.readFileSync(chapterPath, 'utf8');
    const missingSections = [];

    for (const section of requiredSections) {
      if (!content.includes(section)) {
        missingSections.push(section);
      }
    }

    if (missingSections.length > 0) {
      console.log(`❌ Chapter "${chapterDir}" is missing sections:`);
      missingSections.forEach(section => console.log(`   - ${section}`));
      allValid = false;
    } else {
      console.log(`✅ Chapter "${chapterDir}" has all required sections`);
    }
  } else {
    console.log(`⚠️  Chapter "${chapterDir}" does not have an index.md file`);
    allValid = false;
  }
}

console.log('\n' + '='.repeat(50));

if (allValid) {
  console.log('✅ All chapters have the required structure!');
  process.exit(0);
} else {
  console.log('❌ Some chapters are missing required sections!');
  process.exit(1);
}