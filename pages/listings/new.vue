<template>
  <div class="grid-overlay scan-lines">
    <v-container class="py-8">
      <v-row justify="center">
        <v-col cols="12" lg="10">
          <div class="brutalist-card pa-8">
            <div class="micro-text mb-2">INVENTORY_UPLOAD | NEW_ITEM_PROTOCOL</div>
            <h1 class="cyber-heading text-h2 mb-2">ADD LISTING</h1>
            <p class="mb-8" style="font-family: 'JetBrains Mono', monospace; color: #00f0ff;">
              &gt; Upload collectible to marketplace_
            </p>

            <v-form @submit.prevent="handleSubmit" v-if="!success">
              <v-row>
                <!-- Left Column - Essential Info -->
                <v-col cols="12" md="6">
                  <div class="mb-4">
                    <label class="micro-text d-block mb-2">ITEM_TITLE *</label>
                    <v-text-field
                      v-model="form.title"
                      placeholder="e.g., Vintage Star Wars Action Figure"
                      variant="outlined"
                      color="primary"
                      density="comfortable"
                      style="font-family: 'JetBrains Mono', monospace;"
                      :error-messages="errors.title"
                      hide-details="auto"
                      required
                    />
                  </div>

                  <div class="mb-4">
                    <label class="micro-text d-block mb-2">CATEGORY *</label>
                    <v-select
                      v-model="form.category"
                      :items="categories"
                      placeholder="Select category"
                      variant="outlined"
                      color="primary"
                      density="comfortable"
                      style="font-family: 'JetBrains Mono', monospace;"
                      :error-messages="errors.category"
                      hide-details="auto"
                      required
                    />
                  </div>

                  <div class="mb-4">
                    <label class="micro-text d-block mb-2">CONDITION *</label>
                    <v-select
                      v-model="form.condition"
                      :items="conditions"
                      placeholder="Select condition"
                      variant="outlined"
                      color="primary"
                      density="comfortable"
                      style="font-family: 'JetBrains Mono', monospace;"
                      :error-messages="errors.condition"
                      hide-details="auto"
                      required
                    />
                  </div>

                  <v-row>
                    <v-col cols="6">
                      <div class="mb-4">
                        <label class="micro-text d-block mb-2">PRICE_USD *</label>
                        <v-text-field
                          v-model.number="form.price"
                          type="number"
                          step="0.01"
                          placeholder="0.00"
                          prefix="$"
                          variant="outlined"
                          color="primary"
                          density="comfortable"
                          style="font-family: 'JetBrains Mono', monospace;"
                          :error-messages="errors.price"
                          hide-details="auto"
                          required
                        />
                      </div>
                    </v-col>
                    <v-col cols="6">
                      <div class="mb-4">
                        <label class="micro-text d-block mb-2">QUANTITY</label>
                        <v-text-field
                          v-model.number="form.quantity"
                          type="number"
                          placeholder="1"
                          variant="outlined"
                          color="primary"
                          density="comfortable"
                          style="font-family: 'JetBrains Mono', monospace;"
                          hide-details="auto"
                        />
                      </div>
                    </v-col>
                  </v-row>
                </v-col>

                <!-- Right Column - Details -->
                <v-col cols="12" md="6">
                  <div class="mb-4">
                    <label class="micro-text d-block mb-2">DESCRIPTION</label>
                    <v-textarea
                      v-model="form.description"
                      placeholder="Describe your item..."
                      variant="outlined"
                      color="primary"
                      rows="5"
                      style="font-family: 'JetBrains Mono', monospace;"
                      hide-details="auto"
                    />
                  </div>

                  <div class="mb-4">
                    <label class="micro-text d-block mb-2">IMAGES (drag & drop or click)</label>
                    <ImageDropzone
                      v-model="uploadedImages"
                      @upload="handleImageUpload"
                    />
                  </div>

                  <div class="mb-4">
                    <label class="micro-text d-block mb-2">TAGS (comma separated)</label>
                    <v-text-field
                      v-model="tagsInput"
                      placeholder="vintage, rare, collectible"
                      variant="outlined"
                      color="primary"
                      density="comfortable"
                      style="font-family: 'JetBrains Mono', monospace;"
                      hint="Separate tags with commas"
                      persistent-hint
                    />
                  </div>
                </v-col>
              </v-row>

              <v-alert
                v-if="errors.general"
                type="error"
                variant="outlined"
                class="mb-4"
                style="font-family: 'JetBrains Mono', monospace; border-color: #ff3864;"
              >
                <span style="color: #ff3864;">ERROR:</span> {{ errors.general }}
              </v-alert>

              <v-row>
                <v-col cols="12" md="6">
                  <v-btn
                    type="submit"
                    color="primary"
                    size="x-large"
                    block
                    :loading="loading"
                    :disabled="loading"
                    class="neon-border"
                    style="font-family: 'JetBrains Mono', monospace; font-weight: 700;"
                  >
                    ▶ UPLOAD LISTING
                  </v-btn>
                </v-col>
                <v-col cols="12" md="6">
                  <v-btn
                    color="surface-variant"
                    size="x-large"
                    block
                    variant="outlined"
                    to="/browse"
                    style="font-family: 'JetBrains Mono', monospace;"
                  >
                    ◀ CANCEL
                  </v-btn>
                </v-col>
              </v-row>
            </v-form>

            <div v-if="success" class="text-center">
              <v-icon size="64" color="success" class="mb-4 neon-glow">mdi-check-circle</v-icon>
              <h3 class="text-h5 mb-2" style="font-family: 'Orbitron', sans-serif; color: #39ff14;">
                LISTING UPLOADED
              </h3>
              <p class="micro-text mb-4">Item successfully added to marketplace</p>
              <v-btn
                color="primary"
                size="large"
                to="/browse"
                class="neon-border"
                style="font-family: 'JetBrains Mono', monospace;"
              >
                ▶ VIEW MARKETPLACE
              </v-btn>
            </div>
          </div>
        </v-col>
      </v-row>
    </v-container>
  </div>
</template>

<script setup lang="ts">
import { useListingsStore } from '~/stores/listings'

definePageMeta({
  middleware: 'auth',
})

const { data: session } = useAuth()
const listingsStore = useListingsStore()
const router = useRouter()

const form = ref({
  title: '',
  description: '',
  price: null as number | null,
  category: '',
  condition: '',
  quantity: 1,
})

const uploadedImages = ref<Array<{ file?: File; url: string; preview?: string; uploading?: boolean }>>([])
const tagsInput = ref('')
const loading = ref(false)
const success = ref(false)
const errors = ref({
  title: '',
  category: '',
  condition: '',
  price: '',
  general: '',
})

const categories = [
  { title: 'Comics', value: 'comics' },
  { title: 'Posters', value: 'posters' },
  { title: 'Toys', value: 'toys' },
  { title: 'Trading Cards', value: 'trading_cards' },
  { title: 'Game Cards', value: 'game_cards' },
  { title: 'Other', value: 'other' },
]

const conditions = [
  { title: 'Mint', value: 'mint' },
  { title: 'Near Mint', value: 'near_mint' },
  { title: 'Excellent', value: 'excellent' },
  { title: 'Very Good', value: 'very_good' },
  { title: 'Good', value: 'good' },
  { title: 'Fair', value: 'fair' },
  { title: 'Poor', value: 'poor' },
]

const handleSubmit = async () => {
  errors.value = { title: '', category: '', condition: '', price: '', general: '' }

  if (!form.value.title) {
    errors.value.title = 'Title required'
    return
  }

  if (!form.value.category) {
    errors.value.category = 'Category required'
    return
  }

  if (!form.value.condition) {
    errors.value.condition = 'Condition required'
    return
  }

  if (!form.value.price || form.value.price <= 0) {
    errors.value.price = 'Valid price required'
    return
  }

  loading.value = true

  try {
    const images = uploadedImages.value
      .filter(img => img.url)
      .map(img => img.url)

    const tags = tagsInput.value
      .split(',')
      .map(tag => tag.trim())
      .filter(tag => tag.length > 0)

    await listingsStore.createListing(
      {
        ...form.value,
        images,
        tags,
      },
      session.value?.user?.id || ''
    )

    success.value = true

    setTimeout(() => {
      router.push('/browse')
    }, 2000)
  } catch (error: any) {
    errors.value.general = error.message || 'Failed to create listing'
  } finally {
    loading.value = false
  }
}

const handleImageUpload = async (files: File[]) => {
  const formData = new FormData()
  files.forEach(file => formData.append('files', file))

  try {
    const response = await $fetch<{ urls: string[] }>('/api/uploads/images', {
      method: 'POST',
      body: formData,
    })

    const updatedImages = [...uploadedImages.value]
    let urlIndex = 0
    for (let i = 0; i < updatedImages.length; i++) {
      if (updatedImages[i].uploading && urlIndex < response.urls.length) {
        updatedImages[i] = {
          ...updatedImages[i],
          url: response.urls[urlIndex],
          uploading: false,
        }
        urlIndex++
      }
    }
    uploadedImages.value = updatedImages
  } catch (err: any) {
    uploadedImages.value = uploadedImages.value.filter(img => !img.uploading)
    errors.value.general = err?.data?.detail || 'Image upload failed'
  }
}
</script>
