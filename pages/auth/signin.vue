<template>
  <v-container class="fill-height" fluid>
    <v-row align="center" justify="center">
      <v-col cols="12" sm="8" md="6" lg="4">
        <v-card elevation="8">
          <v-card-title class="text-h4 text-center py-6">
            Sign In to CollectorPlace
          </v-card-title>
          
          <v-card-text>
            <v-tabs v-model="tab" grow>
              <v-tab value="credentials">Email/Password</v-tab>
              <v-tab value="social">Social Login</v-tab>
            </v-tabs>

            <v-window v-model="tab" class="mt-6">
              <v-window-item value="credentials">
                <v-form @submit.prevent="handleCredentialsLogin">
                  <v-text-field
                    v-model="email"
                    label="Email"
                    type="email"
                    prepend-inner-icon="mdi-email"
                    variant="outlined"
                    :error-messages="errors.email"
                    required
                  />
                  
                  <v-text-field
                    v-model="password"
                    label="Password"
                    :type="showPassword ? 'text' : 'password'"
                    prepend-inner-icon="mdi-lock"
                    :append-inner-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
                    @click:append-inner="showPassword = !showPassword"
                    variant="outlined"
                    :error-messages="errors.password"
                    required
                  />

                  <v-alert v-if="errors.general" type="error" class="mb-4">
                    {{ errors.general }}
                  </v-alert>

                  <v-btn
                    type="submit"
                    color="primary"
                    size="large"
                    block
                    :loading="loading"
                  >
                    Sign In
                  </v-btn>
                </v-form>

                <v-divider class="my-6" />

                <div class="text-center">
                  <p class="text-body-2">
                    Don't have an account?
                    <NuxtLink to="/auth/signup" class="text-primary">
                      Sign Up
                    </NuxtLink>
                  </p>
                </div>
              </v-window-item>

              <v-window-item value="social">
                <v-btn
                  color="black"
                  size="large"
                  block
                  prepend-icon="mdi-github"
                  class="mb-3"
                  @click="handleSocialLogin('github')"
                  :loading="socialLoading === 'github'"
                >
                  Continue with GitHub
                </v-btn>

                <v-btn
                  color="red"
                  size="large"
                  block
                  prepend-icon="mdi-google"
                  @click="handleSocialLogin('google')"
                  :loading="socialLoading === 'google'"
                >
                  Continue with Google
                </v-btn>
              </v-window-item>
            </v-window>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
const { signIn } = useAuth()
const router = useRouter()

const tab = ref('credentials')
const email = ref('')
const password = ref('')
const showPassword = ref(false)
const loading = ref(false)
const socialLoading = ref<string | null>(null)
const errors = ref({
  email: '',
  password: '',
  general: '',
})

const handleCredentialsLogin = async () => {
  errors.value = { email: '', password: '', general: '' }
  
  if (!email.value) {
    errors.value.email = 'Email is required'
    return
  }
  
  if (!password.value) {
    errors.value.password = 'Password is required'
    return
  }

  loading.value = true

  try {
    const result = await signIn('credentials', {
      email: email.value,
      password: password.value,
      redirect: false,
    })

    if (result?.error) {
      errors.value.general = 'Invalid email or password'
    } else {
      router.push('/')
    }
  } catch (error) {
    errors.value.general = 'An error occurred. Please try again.'
  } finally {
    loading.value = false
  }
}

const handleSocialLogin = async (provider: string) => {
  socialLoading.value = provider
  try {
    await signIn(provider, { callbackUrl: '/' })
  } catch (error) {
    console.error('Social login error:', error)
  } finally {
    socialLoading.value = null
  }
}
</script>
