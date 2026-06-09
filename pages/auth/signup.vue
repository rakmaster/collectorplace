<template>
  <div class="grid-overlay scan-lines">
    <v-container class="fill-height" fluid>
      <v-row align="center" justify="center">
        <v-col cols="12" sm="10" md="8" lg="6">
          <div class="brutalist-card pa-8">
            <div class="micro-text mb-2">AUTH_PROTOCOL | NEW_USER_INIT</div>
            <h1 class="cyber-heading text-h2 mb-2">CREATE ACCOUNT</h1>
            <p class="mb-6" style="font-family: 'JetBrains Mono', monospace; color: #00f0ff;">
              &gt; Initialize your collector profile_
            </p>
            
            <v-form @submit.prevent="handleSignup" v-if="!success">
              <div class="mb-4">
                <label class="micro-text d-block mb-2">EMAIL_ADDRESS *</label>
                <v-text-field
                  v-model="email"
                  type="email"
                  placeholder="user@domain.com"
                  variant="outlined"
                  color="primary"
                  :error-messages="errors.email"
                  density="comfortable"
                  style="font-family: 'JetBrains Mono', monospace;"
                  required
                  hide-details="auto"
                />
              </div>
              
              <div class="mb-4">
                <label class="micro-text d-block mb-2">PASSWORD * (min 8 chars)</label>
                <v-text-field
                  v-model="password"
                  :type="showPassword ? 'text' : 'password'"
                  placeholder="••••••••"
                  :append-inner-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
                  @click:append-inner="showPassword = !showPassword"
                  variant="outlined"
                  color="primary"
                  :error-messages="errors.password"
                  density="comfortable"
                  style="font-family: 'JetBrains Mono', monospace;"
                  required
                  hide-details="auto"
                />
              </div>

              <div class="mb-6">
                <label class="micro-text d-block mb-2">DISPLAY_NAME (optional)</label>
                <v-text-field
                  v-model="name"
                  placeholder="Your collector name"
                  variant="outlined"
                  color="primary"
                  :error-messages="errors.name"
                  density="comfortable"
                  style="font-family: 'JetBrains Mono', monospace;"
                  hide-details="auto"
                />
              </div>

              <v-alert
                v-if="errors.general"
                type="error"
                variant="outlined"
                class="mb-4"
                style="font-family: 'JetBrains Mono', monospace; border-color: #ff3864;"
              >
                <span style="color: #ff3864;">ERROR:</span> {{ errors.general }}
              </v-alert>

              <v-btn
                type="submit"
                color="primary"
                size="x-large"
                block
                :loading="loading"
                :disabled="loading"
                class="neon-border mb-4"
                style="font-family: 'JetBrains Mono', monospace; font-weight: 700;"
              >
                ▶ CREATE ACCOUNT
              </v-btn>
            </v-form>

            <div v-if="success" class="text-center">
              <v-icon size="64" color="success" class="mb-4 neon-glow">mdi-check-circle</v-icon>
              <h3 class="text-h5 mb-2" style="font-family: 'Orbitron', sans-serif; color: #39ff14;">
                ACCOUNT INITIALIZED
              </h3>
              <p class="micro-text mb-4">Redirecting to authentication portal...</p>
              <v-progress-linear indeterminate color="success"></v-progress-linear>
            </div>

            <v-divider class="my-6" style="border-color: #00f0ff; opacity: 0.3;"></v-divider>

            <div class="text-center mb-6" v-if="!success">
              <p class="micro-text mb-4">ALTERNATIVE_AUTH_METHODS</p>
              <v-btn
                variant="outlined"
                color="primary"
                block
                class="mb-3"
                style="font-family: 'JetBrains Mono', monospace;"
                @click="handleSocialSignup('github')"
                :loading="socialLoading === 'github'"
              >
                <v-icon start>mdi-github</v-icon>
                GITHUB_OAUTH
              </v-btn>
              <v-btn
                variant="outlined"
                color="primary"
                block
                style="font-family: 'JetBrains Mono', monospace;"
                @click="handleSocialSignup('google')"
                :loading="socialLoading === 'google'"
              >
                <v-icon start>mdi-google</v-icon>
                GOOGLE_OAUTH
              </v-btn>
            </div>

            <div class="text-center" v-if="!success">
              <p style="font-family: 'JetBrains Mono', monospace; font-size: 0.875rem;">
                <span style="color: #e0e7ff;">Existing user?</span>
                <NuxtLink to="/auth/signin" style="color: #00f0ff; text-decoration: none; margin-left: 0.5rem;">
                  &gt; LOGIN_HERE
                </NuxtLink>
              </p>
            </div>
          </div>
        </v-col>
      </v-row>
    </v-container>
  </div>
</template>

<script setup lang="ts">
const { signIn } = useAuth()
const router = useRouter()

const name = ref('')
const email = ref('')
const password = ref('')
const showPassword = ref(false)
const loading = ref(false)
const socialLoading = ref<string | null>(null)
const success = ref(false)
const errors = ref({
  name: '',
  email: '',
  password: '',
  confirmPassword: '',
  general: '',
})

const handleSignup = async () => {
  errors.value = { name: '', email: '', password: '', confirmPassword: '', general: '' }
  
  if (!email.value) {
    errors.value.email = 'Email is required'
    return
  }
  
  if (!password.value) {
    errors.value.password = 'Password is required'
    return
  }

  if (password.value.length < 8) {
    errors.value.password = 'Password must be at least 8 characters'
    return
  }

  loading.value = true

  try {
    const response = await $fetch('/api/auth/register', {
      method: 'POST',
      body: {
        email: email.value,
        password: password.value,
        name: name.value || null,
      },
    })

    success.value = true
    
    setTimeout(async () => {
      await signIn('credentials', {
        email: email.value,
        password: password.value,
        redirect: false,
      })
      router.push('/')
    }, 1500)
  } catch (error: any) {
    if (error.data?.detail) {
      errors.value.general = error.data.detail
    } else {
      errors.value.general = 'An error occurred. Please try again.'
    }
  } finally {
    loading.value = false
  }
}

const handleSocialSignup = async (provider: string) => {
  socialLoading.value = provider
  try {
    await signIn(provider, { callbackUrl: '/' })
  } catch (error) {
    console.error('Social signup error:', error)
  } finally {
    socialLoading.value = null
  }
}
</script>
