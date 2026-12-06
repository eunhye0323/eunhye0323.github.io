import defaultTheme from 'tailwindcss/defaultTheme';
import typography from '@tailwindcss/typography';

/** @type {import('tailwindcss').Config} */
export default {
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,ts,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['InterVariable', 'Inter', 'Noto Sans KR', 'Apple SD Gothic Neo', 'Malgun Gothic', ...defaultTheme.fontFamily.sans],
        heading: ['InterVariable', 'Inter', 'Noto Sans KR', 'Apple SD Gothic Neo', 'Malgun Gothic', ...defaultTheme.fontFamily.sans],
      },
      colors: {
        primary: '#087CB0',
        accent: {
          DEFAULT: '#38BDF8',
          light: '#E8F7FF',
          ink: '#087CB0',
        },
      },
    },
  },
  plugins: [typography],
};
