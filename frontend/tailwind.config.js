/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#1E40AF', // Azul industrial
          light: '#3B82F6',
          dark: '#1E3A8A',
        },
        secondary: {
          DEFAULT: '#EA580C', // Naranja minería
          light: '#F97316',
          dark: '#C2410C',
        },
        success: '#16A34A',
        warning: '#CA8A04',
        error: '#DC2626',
        background: '#F3F4F6',
        surface: '#FFFFFF',
      }
    },
  },
  plugins: [],
}
