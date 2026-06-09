<template>
  <div
    class="dropzone"
    :class="{ 'dropzone--active': isDragging, 'dropzone--has-files': modelValue.length > 0 }"
    @dragenter.prevent="isDragging = true"
    @dragover.prevent="isDragging = true"
    @dragleave.prevent="isDragging = false"
    @drop.prevent="handleDrop"
    @click="openFilePicker"
  >
    <input
      ref="fileInput"
      type="file"
      multiple
      accept="image/jpeg,image/png,image/webp,image/gif"
      style="display: none;"
      @change="handleFileSelect"
    />

    <div v-if="modelValue.length === 0" class="dropzone__empty">
      <v-icon size="48" color="primary" class="mb-2">mdi-cloud-upload</v-icon>
      <p class="micro-text mb-1">DRAG & DROP IMAGES HERE</p>
      <p class="micro-text" style="opacity: 0.5;">or click to browse • JPEG, PNG, WebP, GIF • max 10MB each</p>
    </div>

    <div v-else class="dropzone__preview">
      <div
        v-for="(img, index) in modelValue"
        :key="img.url || index"
        class="dropzone__thumb"
      >
        <img :src="img.preview || img.url" :alt="`Image ${index + 1}`" />
        <div class="dropzone__thumb-overlay">
          <v-btn
            icon
            size="x-small"
            color="error"
            variant="flat"
            @click.stop="removeImage(index)"
          >
            <v-icon size="14">mdi-close</v-icon>
          </v-btn>
        </div>
        <div v-if="img.uploading" class="dropzone__thumb-loading">
          <v-progress-circular size="24" width="2" indeterminate color="primary" />
        </div>
      </div>

      <div class="dropzone__add" @click.stop="openFilePicker">
        <v-icon color="primary">mdi-plus</v-icon>
        <span class="micro-text">ADD</span>
      </div>
    </div>

    <v-alert
      v-if="error"
      type="error"
      variant="tonal"
      density="compact"
      class="mt-2"
      closable
      @click:close="error = ''"
    >
      {{ error }}
    </v-alert>
  </div>
</template>

<script setup lang="ts">
export interface ImageFile {
  file?: File
  url: string
  preview?: string
  uploading?: boolean
}

const props = defineProps<{
  modelValue: ImageFile[]
}>()

const emit = defineEmits<{
  (e: 'update:modelValue', value: ImageFile[]): void
  (e: 'upload', files: File[]): void
}>()

const fileInput = ref<HTMLInputElement | null>(null)
const isDragging = ref(false)
const error = ref('')

const ALLOWED_TYPES = ['image/jpeg', 'image/png', 'image/webp', 'image/gif']
const MAX_SIZE = 10 * 1024 * 1024
const MAX_FILES = 10

function openFilePicker() {
  fileInput.value?.click()
}

function validateFiles(files: File[]): File[] {
  error.value = ''

  const currentCount = props.modelValue.length
  if (currentCount + files.length > MAX_FILES) {
    error.value = `Maximum ${MAX_FILES} images allowed. You can add ${MAX_FILES - currentCount} more.`
    files = files.slice(0, MAX_FILES - currentCount)
  }

  const valid: File[] = []
  for (const file of files) {
    if (!ALLOWED_TYPES.includes(file.type)) {
      error.value = `"${file.name}" is not a supported image type.`
      continue
    }
    if (file.size > MAX_SIZE) {
      error.value = `"${file.name}" exceeds 10MB limit.`
      continue
    }
    valid.push(file)
  }

  return valid
}

function handleDrop(e: DragEvent) {
  isDragging.value = false
  const files = Array.from(e.dataTransfer?.files || [])
  processFiles(files)
}

function handleFileSelect(e: Event) {
  const input = e.target as HTMLInputElement
  const files = Array.from(input.files || [])
  processFiles(files)
  input.value = ''
}

function processFiles(files: File[]) {
  const valid = validateFiles(files)
  if (valid.length === 0) return

  const newImages: ImageFile[] = valid.map(file => ({
    file,
    url: '',
    preview: URL.createObjectURL(file),
    uploading: true,
  }))

  emit('update:modelValue', [...props.modelValue, ...newImages])
  emit('upload', valid)
}

function removeImage(index: number) {
  const img = props.modelValue[index]
  if (img.preview && img.preview.startsWith('blob:')) {
    URL.revokeObjectURL(img.preview)
  }
  const updated = [...props.modelValue]
  updated.splice(index, 1)
  emit('update:modelValue', updated)
}
</script>

<style scoped>
.dropzone {
  border: 2px dashed rgba(0, 240, 255, 0.4);
  border-radius: 8px;
  padding: 24px;
  cursor: pointer;
  transition: all 0.2s ease;
  background: rgba(0, 240, 255, 0.02);
  min-height: 160px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.dropzone--active {
  border-color: #00f0ff;
  background: rgba(0, 240, 255, 0.08);
  box-shadow: 0 0 20px rgba(0, 240, 255, 0.2);
}

.dropzone--has-files {
  padding: 12px;
}

.dropzone__empty {
  text-align: center;
  font-family: 'JetBrains Mono', monospace;
}

.dropzone__preview {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  width: 100%;
}

.dropzone__thumb {
  position: relative;
  width: 75px;
  height: 100px;
  border-radius: 4px;
  overflow: hidden;
  border: 1px solid rgba(0, 240, 255, 0.3);
}

.dropzone__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.dropzone__thumb-overlay {
  position: absolute;
  top: 4px;
  right: 4px;
  opacity: 0;
  transition: opacity 0.2s;
}

.dropzone__thumb:hover .dropzone__thumb-overlay {
  opacity: 1;
}

.dropzone__thumb-loading {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.6);
}

.dropzone__add {
  width: 75px;
  height: 100px;
  border: 2px dashed rgba(0, 240, 255, 0.3);
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: border-color 0.2s;
}

.dropzone__add:hover {
  border-color: #00f0ff;
}
</style>
