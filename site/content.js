// Site content for David T Etler's portfolio island.
// Edit this file to change what the island's cards and the text version say.
// Anything left empty is hidden from visitors. Add #draft to the page address to see the empty slots marked.
window.SITE = {
  name: 'David T Etler',
  role: 'Creative Media & Technical Producer',
  email: 'dtetler@gmail.com',
  resume: '',       // link to a résumé PDF
  places: [
    {
      id: 'lounge', place: 'Outdoor lounge', short: 'Podcast', title: 'The Short Coat Podcast',
      lead: 'I created and host The Short Coat Podcast at the University of Iowa Carver College of Medicine: the longest-running medical school podcast, built on roundtable conversations with medical students about their education.',
      facts: [
        'More than 600 episodes over 13 years',
        'Featured by the AAMC (Association of American Medical Colleges) as a top podcast for pre-medical students',
        'More than 30,000 downloads a month, with national distribution through the MedEd Media Network',
        'Improving Our Workplace Award (2019) for its contribution to admissions recruiting',
        'Staff advisor to the SCP Media Lab, the student organization I helped found to find, develop and schedule episodes'
      ],
      todo: 'Two to four standout episodes, each with one line on your role and a link',
      items: []   // { title: '', note: '', url: '' }
    },
    {
      id: 'screen', place: 'Movie screen', short: 'Video', title: 'Video projects',
      lead: 'I produce about ten videos a year for medical education, from planning and multi-camera shoots to editing in Premiere Pro and 4K-to-1080p delivery.',
      facts: [
        'I also design brochures, logos, conference posters and social media content'
      ],
      todo: 'Links to the videos below, and one or two more',
      items: [
        { title: 'Patient storytelling project', note: 'Marginalized patients describe their experiences, for teaching the social determinants of health', url: '' },
        { title: 'Study techniques series', note: 'With the Medical Student Counseling Center', url: '' },
        { title: 'Healthcare translator series', note: 'Training medical students to work with translators', url: '' },
        { title: 'Student mistreatment policy videos', note: 'Explaining the college policy', url: '' }
      ]
    },
    {
      id: 'fire', place: 'Fire pit', short: 'Voice', title: 'Voice',
      lead: 'I do voiceover work.',
      facts: [],
      todo: 'A voiceover reel and one or two samples, each with a link',
      items: []
    },
    {
      id: 'shed', place: 'Shed', short: 'Tools', title: 'Tools and systems',
      lead: 'I design and direct workflow automation and media tools, built with AI assistance.',
      facts: [
        'MSPE (Medical Student Performance Evaluation) automation app, built with university developers and offices across the college to pull data from several sources',
        'Virtual admissions visits: live conversations between prospective students and staff',
        'Short Coat Copywriting Assistant: a React app that writes episode promotion copy from transcripts',
        'Podcast production tools in Google Apps Script: co-host signups, calendars and email alerts',
        'Podcast analytics dashboard and a video player for recording sessions'
      ],
      todo: 'A screenshot or short write-up for each tool',
      items: []
    },
    {
      id: 'tower', place: 'Clock tower', short: 'About', title: 'About',
      lead: '24 years creating educational media, building technical systems and managing projects at the University of Iowa Carver College of Medicine.',
      facts: [
        'Creative Media Specialist since March 2026',
        'Ran the Examined Life Conference on writing, arts and humanities in medicine for 13 years: up to 200 attendees, 97% rated it good to excellent, and it moved online during the pandemic',
        'Coordinator of the annual Health Science Campus Art Show',
        'Three-time University of Iowa Improving Our Workplace Award winner',
        'Before Iowa: training coordinator and operations manager at UMass Transit, where I rebuilt the commercial driver training program and made its first website (1995), and administrative support at MTV Networks in New York',
        'BA in Psychology, University of Massachusetts Amherst'
      ],
      todo: 'A short bio paragraph and a photo',
      items: []
    },
    {
      id: 'bench', place: 'Beach chairs', short: 'Contact', title: 'Contact',
      lead: 'Get in touch.',
      facts: [],
      todo: 'Résumé link (set resume at the top of this file)',
      items: []
    }
  ]
};
