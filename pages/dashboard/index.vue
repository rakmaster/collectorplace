<template>
  <div class="grid-overlay scan-lines">
    <v-container class="py-8">
      <div class="micro-text mb-2">USER_DASHBOARD | CONTROL_PANEL</div>
      <h1 class="cyber-heading text-h2 mb-8">DASHBOARD</h1>

      <v-row>
        <v-col cols="12" md="4">
          <div class="brutalist-card pa-6 text-center">
            <div class="micro-text mb-2">ACTIVE_LISTINGS</div>
            <div class="text-h3" style="font-family: 'Orbitron', sans-serif; color: #00f0ff;">
              {{ userListings.length }}
            </div>
          </div>
        </v-col>
        <v-col cols="12" md="4">
          <div class="brutalist-card pa-6 text-center">
            <div class="micro-text mb-2">TOTAL_VIEWS</div>
            <div class="text-h3" style="font-family: 'Orbitron', sans-serif; color: #39ff14;">
              {{ totalViews }}
            </div>
          </div>
        </v-col>
        <v-col cols="12" md="4">
          <div class="brutalist-card pa-6 text-center">
            <div class="micro-text mb-2">TOTAL_FAVORITES</div>
            <div class="text-h3" style="font-family: 'Orbitron', sans-serif; color: #f0f;">
              {{ totalFavorites }}
            </div>
          </div>
        </v-col>
      </v-row>

      <v-row class="mt-8">
        <v-col cols="12">
          <div class="d-flex align-center justify-space-between mb-4">
            <h2 class="text-h5" style="font-family: 'Orbitron', sans-serif; color: #00f0ff;">
              RECENT LISTINGS
            </h2>
            <v-btn
              color="primary"
              variant="outlined"
              to="/dashboard/listings"
              style="font-family: 'JetBrains Mono', monospace;"
            >
              ▶ VIEW ALL
            </v-btn>
          </div>

          <v-list v-if="userListings.length > 0" style="background: transparent;">
            <v-list-item
              v-for="listing in userListings.slice(0, 5)"
              :key="listing.id"
              :to="`/listings/${listing.id}`"
              class="brutalist-card mb-2 pa-4"
            >
              <template #prepend>
                <v-avatar size="48" rounded="sm" class="mr-4">
                  <v-img v-if="listing.images?.length" :src="listing.images[0]" />
                  <v-icon v-else color="primary">mdi-image</v-icon>
                </v-avatar>
              </template>
              <v-list-item-title style="font-family: 'JetBrains Mono', monospace; color: #e0e7ff;">
                {{ listing.title }}
              </v-list-item-title>
              <v-list-item-subtitle class="micro-text">
                ${{ listing.price }} • {{ listing.views }} views • {{ listing.status }}
              </v-list-item-subtitle>
            </v-list-item>
          </v-list>

          <div v-else class="brutalist-card pa-8 text-center">
            <v-icon size="48" color="primary" class="mb-4">mdi-package-variant</v-icon>
            <p class="micro-text mb-4">NO_LISTINGS_FOUND</p>
            <v-btn
              color="primary"
              to="/listings/new"
              style="font-family: 'JetBrains Mono', monospace;"
            >
              + CREATE FIRST LISTING
            </v-btn>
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

const userListings = computed(() => listingsStore.userListings)
const totalViews = computed(() => userListings.value.reduce((sum, l) => sum + (l.views || 0), 0))
const totalFavorites = computed(() => userListings.value.reduce((sum, l) => sum + (l.favorites || 0), 0))

onMounted(async () => {
  if (session.value?.user?.id) {
    await listingsStore.fetchUserListings(session.value.user.id)
  }
})
</script>
