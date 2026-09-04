/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'ethica-dark': '#0F2C23', // Deep forest green
        'ethica-primary': '#2D6A4F', // Rich green
        'ethica-secondary': '#52B788', // Soft green
        'ethica-accent': '#D8F3DC', // Pale green
        'ethica-light': '#F1FAEE', // Off-white/Ice
        'ocean-blue': '#1B4332',
      }
    },
  },
  plugins: [],
}
