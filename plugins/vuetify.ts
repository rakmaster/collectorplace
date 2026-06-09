import { createVuetify } from 'vuetify'
import * as components from 'vuetify/components'
import * as directives from 'vuetify/directives'
import '@mdi/font/css/materialdesignicons.css'
import 'vuetify/styles'

export default defineNuxtPlugin((app) => {
  const vuetify = createVuetify({
    components,
    directives,
    theme: {
      defaultTheme: 'cyberpunk',
      themes: {
        cyberpunk: {
          dark: true,
          colors: {
            background: '#0a0e27',
            surface: '#141b3d',
            primary: '#00f0ff',
            secondary: '#ff2e97',
            accent: '#b4ff39',
            error: '#ff3864',
            info: '#00d4ff',
            success: '#39ff14',
            warning: '#ffbd39',
            'surface-variant': '#1a2142',
            'on-surface': '#e0e7ff',
            'terminal-bg': '#1e1e2e',
            'terminal-green': '#39ff14',
            'terminal-blue': '#00d4ff',
            'terminal-yellow': '#ffbd39',
            'terminal-magenta': '#ff2e97',
          },
        },
      },
    },
  })
  app.vueApp.use(vuetify)
})
