<template>
  <div class="grid-overlay scan-lines">
    <v-container class="py-8">
      <div class="micro-text mb-2">USER_DASHBOARD | INVENTORY_MANAGER</div>
      <div class="d-flex align-center justify-space-between mb-8">
        <h1 class="cyber-heading text-h2">MY LISTINGS</h1>
        <v-btn
          color="primary"
          size="large"
          to="/listings/new"
          class="neon-border"
          style="font-family: 'JetBrains Mono', monospace; font-weight: 700;"
        >
          + NEW LISTING
        </v-btn>
      </div>

      <v-alert
        v-if="listingsStore.error"
        type="error"
        variant="outlined"
        class="mb-4"
        style="font-family: 'JetBrains Mono', monospace; border-color: #ff3864;"
      >
        {{ listingsStore.error }}
      </v-alert>

      <div v-if="listingsStore.loading" class="text-center py-12">
        <v-progress-circular indeterminate color="primary" size="48" />
        <p class="micro-text mt-4">LOADING_INVENTORY...</p>
      </div>

      <div v-else-if="userListings.length === 0" class="brutalist-card pa-12 text-center">
        <v-icon size="64" color="primary" class="mb-4">mdi-package-variant</v-icon>
        <h3 class="text-h5 mb-2" style="font-family: 'Orbitron', sans-serif; color: #00f0ff;">
          NO LISTINGS YET
        </h3>
        <p class="micro-text mb-6">Create your first listing to start selling</p>
        <v-btn
          color="primary"
          size="large"
          to="/listings/new"
          class="neon-border"
          style="font-family: 'JetBrains Mono', monospace;"
        >
          + CREATE LISTING
        </v-btn>
      </div>

      <v-table v-else class="brutalist-card" style="background: transparent;">
        <thead>
          <tr>
            <th class="micro-text">IMAGE</th>
            <th class="micro-text">TITLE</th>
            <th class="micro-text">PRICE</th>
            <th class="micro-text">STATUS</th>
            <th class="micro-text">VIEWS</th>
            <th class="micro-text">ACTIONS</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="listing in userListings" :key="listing.id">
            <td>
              <v-avatar size="40" rounded="sm">
                <v-img v-if="listing.images?.length" :src="listing.images[0]" />
                <v-icon v-else color="primary" size="20">mdi-image</v-icon>
              </v-avatar>
            </td>
            <td style="font-family: 'JetBrains Mono', monospace; color: #e0e7ff;">
              <NuxtLink :to="`/listings/${listing.id}`" class="text-decoration-none" style="color: #00f0ff;">
                {{ listing.title }}
              </NuxtLink>
            </td>
            <td style="font-family: 'JetBrains Mono', monospace; color: #39ff14;">
              ${{ listing.price.toFixed(2) }}
            </td>
            <td>
              <v-chip
                :color="listing.status === 'active' ? 'success' : 'warning'"
                size="small"
                variant="flat"
                style="font-family: 'JetBrains Mono', monospace; font-size: 0.7rem;"
              >
                {{ listing.status?.toUpperCase() }}
              </v-chip>
            </td>
            <td class="micro-text">{{ listing.views }}</td>
            <td>
              <v-btn
                icon
                size="small"
                variant="text"
                color="error"
                @click="confirmDelete(listing)"
              >
                <v-icon size="18">mdi-delete</v-icon>
              </v-btn>
            </td>
          </tr>
        </tbody>
      </v-table>

      <v-dialog v-model="deleteDialog" max-width="400">
        <v-card class="brutalist-card pa-6">
          <v-card-title class="micro-text" style="color: #ff3864;">
            CONFIRM_DELETE
          </v-card-title>
          <v-card-text style="font-family: 'JetBrains Mono', monospace; color: #e0e7ff;">
            Delete "{{ listingToDelete?.title }}"? This cannot be undone.
          </v-card-text>
          <v-card-actions>
            <v-spacer />
            <v-btn variant="text" @click="deleteDialog = false" style="font-family: 'JetBrains Mono', monospace;">
              CANCEL
            </v-btn>
            <v-btn color="error" variant="flat" @click="handleDelete" style="font-family: 'JetBrains Mono', monospace;">
              ▶ DELETE
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
    </v-container>
  </div>
</template>

<script setup lang="ts">
import { useListingsStore } from '~/stores/listings'
import type { Listing } from '~/stores/listings'

definePageMeta({
  middleware: 'auth',
})

const { data: session } = useAuth()
const listingsStore = useListingsStore()

const userListings = computed(() => listingsStore.userListings)
const deleteDialog = ref(false)
const listingToDelete = ref<Listing | null>(null)

const confirmDelete = (listing: Listing) => {
  listingToDelete.value = listing
  deleteDialog.value = true
}

const handleDelete = async () => {
  if (!listingToDelete.value || !session.value?.user?.id) return
  await listingsStore.deleteListing(listingToDelete.value.id, session.value.user.id)
  deleteDialog.value = false
  listingToDelete.value = null
}

onMounted(async () => {
  if (session.value?.user?.id) {
    await listingsStore.fetchUserListings(session.value.user.id)
  }
})
</script>
