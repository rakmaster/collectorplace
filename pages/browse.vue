<template>
  <v-container fluid>
      <v-row>
        <v-col cols="12" md="3">
          <v-card>
            <v-card-title>Filters</v-card-title>
            <v-card-text>
              <v-select
                v-model="filters.category"
                :items="categories"
                label="Category"
                clearable
                variant="outlined"
                density="compact"
                @update:model-value="applyFilters"
              ></v-select>

              <v-select
                v-model="filters.condition"
                :items="conditions"
                label="Condition"
                clearable
                variant="outlined"
                density="compact"
                class="mt-4"
                @update:model-value="applyFilters"
              ></v-select>

              <v-text-field
                v-model.number="filters.min_price"
                label="Min Price"
                type="number"
                prefix="$"
                variant="outlined"
                density="compact"
                class="mt-4"
                @update:model-value="applyFilters"
              ></v-text-field>

              <v-text-field
                v-model.number="filters.max_price"
                label="Max Price"
                type="number"
                prefix="$"
                variant="outlined"
                density="compact"
                @update:model-value="applyFilters"
              ></v-text-field>

              <v-btn block color="primary" @click="applyFilters" class="mt-4">
                Apply Filters
              </v-btn>
              <v-btn block variant="outlined" @click="clearFilters" class="mt-2">
                Clear Filters
              </v-btn>
            </v-card-text>
          </v-card>
        </v-col>

        <v-col cols="12" md="9">
          <v-card>
            <v-card-title class="d-flex justify-space-between align-center">
              <span>Browse Collectibles</span>
              <v-chip v-if="!loading">{{ listings.length }} items</v-chip>
            </v-card-title>
            <v-divider></v-divider>

            <v-card-text v-if="loading" class="text-center py-12">
              <v-progress-circular indeterminate color="primary" size="64"></v-progress-circular>
            </v-card-text>

            <v-card-text v-else-if="listings.length === 0" class="text-center py-12">
              <v-icon size="64" color="grey">mdi-package-variant</v-icon>
              <p class="text-h6 mt-4">No items found</p>
              <p class="text-body-2 text-medium-emphasis">Try adjusting your filters</p>
            </v-card-text>

            <v-card-text v-else>
              <v-row>
                <v-col
                  v-for="listing in listings"
                  :key="listing.id"
                  cols="12"
                  sm="6"
                  md="4"
                  lg="3"
                >
                  <v-card :to="`/listings/${listing.id}`" hover height="100%">
                    <v-img
                      :src="
                        listing.images[0] || 'https://via.placeholder.com/300x300?text=No+Image'
                      "
                      height="200"
                      cover
                    >
                      <template #placeholder>
                        <v-row class="fill-height ma-0" align="center" justify="center">
                          <v-progress-circular indeterminate color="grey"></v-progress-circular>
                        </v-row>
                      </template>
                    </v-img>

                    <v-card-title class="text-truncate">{{ listing.title }}</v-card-title>

                    <v-card-subtitle>
                      <v-chip size="small" class="mr-1">{{ listing.category }}</v-chip>
                      <v-chip size="small" color="info">{{ listing.condition }}</v-chip>
                    </v-card-subtitle>

                    <v-card-text>
                      <div class="text-h6 text-success mb-2">${{ listing.price.toFixed(2) }}</div>
                      <div class="d-flex align-center text-caption text-medium-emphasis">
                        <v-icon size="small" class="mr-1">mdi-eye</v-icon>
                        {{ listing.views }}
                        <v-icon size="small" class="ml-3 mr-1">mdi-heart</v-icon>
                        {{ listing.favorites }}
                      </div>
                    </v-card-text>

                    <v-card-actions>
                      <v-chip size="small" prepend-icon="mdi-account">
                        {{ listing.seller_name || 'Anonymous' }}
                      </v-chip>
                      <v-spacer></v-spacer>
                      <v-chip size="small" color="success" v-if="listing.quantity > 0">
                        In Stock
                      </v-chip>
                    </v-card-actions>
                  </v-card>
                </v-col>
              </v-row>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>
  </v-container>
</template>

<script setup lang="ts">
import { useListingsStore } from '~/stores/listings'

const route = useRoute()
const listingsStore = useListingsStore()

const { listings, loading } = storeToRefs(listingsStore)

const filters = ref({
  category: (route.query.category as string) || undefined,
  condition: undefined as string | undefined,
  min_price: undefined as number | undefined,
  max_price: undefined as number | undefined,
  search: (route.query.search as string) || undefined,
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

const applyFilters = () => {
  listingsStore.fetchListings({
    category: filters.value.category,
    min_price: filters.value.min_price,
    max_price: filters.value.max_price,
    search: filters.value.search,
    status: 'active',
  })
}

const clearFilters = () => {
  filters.value = {
    category: undefined,
    condition: undefined,
    min_price: undefined,
    max_price: undefined,
    search: undefined,
  }
  applyFilters()
}

onMounted(() => {
  applyFilters()
})

watch(
  () => route.query,
  newQuery => {
    filters.value.category = (newQuery.category as string) || undefined
    filters.value.search = (newQuery.search as string) || undefined
    applyFilters()
  }
)
</script>
