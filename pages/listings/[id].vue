<template>
  <v-container v-if="loading" class="text-center py-12">
      <v-progress-circular indeterminate color="primary" size="64"></v-progress-circular>
    </v-container>

    <v-container v-else-if="listing">
      <v-row>
        <v-col cols="12" md="6">
          <v-carousel v-if="listing.images.length" height="500" hide-delimiters>
            <v-carousel-item
              v-for="(image, index) in listing.images"
              :key="index"
              :src="image"
              cover
            ></v-carousel-item>
          </v-carousel>
          <v-img
            v-else
            src="https://via.placeholder.com/500x500?text=No+Image"
            height="500"
          ></v-img>
        </v-col>

        <v-col cols="12" md="6">
          <v-card>
            <v-card-title class="text-h4">{{ listing.title }}</v-card-title>
            <v-card-subtitle class="mt-2">
              <v-chip class="mr-2" prepend-icon="mdi-tag">{{ listing.category }}</v-chip>
              <v-chip color="info" prepend-icon="mdi-star">{{ listing.condition }}</v-chip>
            </v-card-subtitle>

            <v-card-text>
              <div class="text-h3 text-success my-4">${{ listing.price.toFixed(2) }}</div>

              <v-divider class="my-4"></v-divider>

              <div class="mb-4">
                <div class="text-subtitle-1 font-weight-bold mb-2">Description</div>
                <p class="text-body-1">{{ listing.description || 'No description provided' }}</p>
              </div>

              <v-divider class="my-4"></v-divider>

              <v-row dense>
                <v-col cols="6">
                  <div class="text-caption text-medium-emphasis">Quantity</div>
                  <div class="text-body-1">{{ listing.quantity }}</div>
                </v-col>
                <v-col cols="6">
                  <div class="text-caption text-medium-emphasis">Status</div>
                  <v-chip :color="listing.status === 'active' ? 'success' : 'grey'" size="small">
                    {{ listing.status }}
                  </v-chip>
                </v-col>
                <v-col cols="6" class="mt-4">
                  <div class="text-caption text-medium-emphasis">Views</div>
                  <div class="text-body-1">
                    <v-icon size="small">mdi-eye</v-icon>
                    {{ listing.views }}
                  </div>
                </v-col>
                <v-col cols="6" class="mt-4">
                  <div class="text-caption text-medium-emphasis">Favorites</div>
                  <div class="text-body-1">
                    <v-icon size="small">mdi-heart</v-icon>
                    {{ listing.favorites }}
                  </div>
                </v-col>
              </v-row>

              <v-divider class="my-4"></v-divider>

              <div v-if="listing.tags.length" class="mb-4">
                <div class="text-subtitle-1 font-weight-bold mb-2">Tags</div>
                <v-chip v-for="tag in listing.tags" :key="tag" size="small" class="mr-2 mb-2">
                  {{ tag }}
                </v-chip>
              </div>

              <v-divider class="my-4"></v-divider>

              <div class="mb-4">
                <div class="text-subtitle-1 font-weight-bold mb-2">Seller</div>
                <v-chip prepend-icon="mdi-account">
                  {{ listing.seller_name || 'Anonymous' }}
                </v-chip>
              </div>

              <div class="text-caption text-medium-emphasis">
                Listed {{ formatDate(listing.created_at) }}
              </div>
            </v-card-text>

            <v-card-actions class="pa-4">
              <v-btn
                v-if="isOwner"
                color="primary"
                variant="outlined"
                :to="`/listings/${listing.id}/edit`"
                prepend-icon="mdi-pencil"
              >
                Edit Listing
              </v-btn>
              <v-btn
                v-else-if="listing.status === 'active'"
                color="primary"
                size="large"
                block
                prepend-icon="mdi-cart"
              >
                Contact Seller
              </v-btn>
              <v-btn v-else color="grey" size="large" block disabled> Unavailable </v-btn>
            </v-card-actions>
          </v-card>
        </v-col>
      </v-row>

      <v-row class="mt-8">
        <v-col cols="12">
          <v-card>
            <v-card-title>Similar Items</v-card-title>
            <v-card-text>
              <p class="text-body-2 text-medium-emphasis">Coming soon...</p>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>
    </v-container>

  <v-container v-else class="text-center py-12">
    <v-icon size="64" color="grey">mdi-alert-circle</v-icon>
    <p class="text-h6 mt-4">Listing not found</p>
    <v-btn to="/browse" color="primary" class="mt-4">Browse Listings</v-btn>
  </v-container>
</template>

<script setup lang="ts">
import { useListingsStore } from '~/stores/listings'

const route = useRoute()
const { data: session } = useAuth()
const listingsStore = useListingsStore()

const { currentListing: listing, loading } = storeToRefs(listingsStore)

const isOwner = computed(() => {
  return session.value?.user?.id === listing.value?.seller_id
})

const formatDate = (date: string) => {
  return new Date(date).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  })
}

onMounted(async () => {
  const id = route.params.id as string
  await listingsStore.fetchListing(id)
})
</script>
