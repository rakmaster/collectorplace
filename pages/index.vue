<template>
  <div class="grid-overlay">
    <v-container class="scan-lines">
      <!-- Hero Section -->
      <v-row class="my-12">
        <v-col cols="12">
          <div class="text-center position-relative">
            <div class="micro-text mb-2">SYSTEM_ID: CP-MKT-2026 | STATUS: ONLINE | LATENCY: 12ms</div>
            <h1 class="cyber-heading text-h1 mb-4 glitch">COLLECTOR//PLACE</h1>
            <p class="text-h5 mb-6" style="font-family: 'JetBrains Mono', monospace; color: #00f0ff;">
              &gt; MARKET-DRIVEN PRICING PROTOCOL ACTIVE_
            </p>
            <div class="d-flex justify-center gap-4 flex-wrap">
              <v-btn
                color="primary"
                size="x-large"
                to="/browse"
                variant="flat"
                class="neon-border px-8"
                style="font-family: 'JetBrains Mono', monospace; font-weight: 700;"
              >
                ▶ BROWSE INVENTORY
              </v-btn>
              <v-btn
                v-if="status === 'authenticated'"
                color="secondary"
                size="x-large"
                to="/listings/new"
                variant="flat"
                class="neon-border px-8"
                style="font-family: 'JetBrains Mono', monospace; font-weight: 700;"
              >
                + NEW LISTING
              </v-btn>
              <v-btn
                v-else
                color="secondary"
                size="x-large"
                to="/auth/signup"
                variant="flat"
                class="neon-border px-8"
                style="font-family: 'JetBrains Mono', monospace; font-weight: 700;"
              >
                ◆ INITIALIZE
              </v-btn>
            </div>
          </div>
        </v-col>
      </v-row>

      <!-- Features Section -->
      <v-row class="my-16">
        <v-col cols="12" md="4" v-for="(feature, idx) in features" :key="feature.title">
          <div class="brutalist-card pa-6 h-100">
            <div class="micro-text mb-2">MODULE_{{ String(idx + 1).padStart(2, '0') }} | {{ feature.code }}</div>
            <v-icon :icon="feature.icon" size="48" color="primary" class="mb-3 neon-glow"></v-icon>
            <h3 class="text-h5 mb-3" style="font-family: 'Orbitron', sans-serif; color: #00f0ff;">
              {{ feature.title }}
            </h3>
            <p class="text-body-2" style="font-family: 'JetBrains Mono', monospace; line-height: 1.6;">
              {{ feature.description }}
            </p>
            <div class="terminal-badge mt-4">{{ feature.status }}</div>
          </div>
        </v-col>
      </v-row>

      <v-row class="my-8">
        <v-col cols="12">
          <div class="d-flex justify-space-between align-center mb-4">
            <h2 class="text-h4">Recent Listings</h2>
            <v-btn to="/browse" variant="text" append-icon="mdi-arrow-right">View All</v-btn>
          </div>
        </v-col>
      </v-row>

      <v-row v-if="loading">
        <v-col cols="12" class="text-center">
          <v-progress-circular indeterminate color="primary"></v-progress-circular>
        </v-col>
      </v-row>

      <v-row v-else-if="listings.length">
        <v-col
          v-for="listing in listings.slice(0, 8)"
          :key="listing.id"
          cols="12"
          sm="6"
          md="3"
        >
          <v-card :to="`/listings/${listing.id}`" hover>
            <v-img
              :src="listing.images[0] || 'https://via.placeholder.com/300x300?text=No+Image'"
              height="200"
              cover
            ></v-img>
            <v-card-title class="text-truncate">{{ listing.title }}</v-card-title>
            <v-card-subtitle>
              <v-chip size="small" class="mr-2">{{ listing.category }}</v-chip>
              <v-chip size="small" color="success">${{ listing.price }}</v-chip>
            </v-card-subtitle>
            <v-card-text>
              <div class="d-flex align-center text-caption">
                <v-icon size="small" class="mr-1">mdi-eye</v-icon>
                {{ listing.views }}
                <v-icon size="small" class="ml-3 mr-1">mdi-heart</v-icon>
                {{ listing.favorites }}
              </div>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>

      <v-row v-else>
        <v-col cols="12" class="text-center">
          <p class="text-h6 text-medium-emphasis">No listings yet. Be the first to create one!</p>
        </v-col>
      </v-row>

      <!-- CTA Section -->
      <v-row class="my-16">
        <v-col cols="12" md="6">
          <div class="brutalist-card pa-8" style="border-color: #00f0ff;">
            <div class="micro-text mb-2">USER_TYPE: COLLECTOR | ACCESS_LEVEL: STANDARD</div>
            <h3 class="text-h3 mb-4" style="font-family: 'Orbitron', sans-serif; color: #00f0ff;">
              &gt; COLLECTORS_
            </h3>
            <p class="text-body-1 mb-4" style="font-family: 'JetBrains Mono', monospace; line-height: 1.8;">
              // Discover rare artifacts<br>
              // Track real-time valuations<br>
              // Build verified collections<br>
              // Access global marketplace
            </p>
            <v-btn
              size="large"
              color="primary"
              variant="flat"
              to="/browse"
              class="neon-border"
              style="font-family: 'JetBrains Mono', monospace;"
            >
              ▶ ENTER MARKETPLACE
            </v-btn>
          </div>
        </v-col>
        <v-col cols="12" md="6">
          <div class="brutalist-card pa-8" style="border-color: #ff2e97;">
            <div class="micro-text mb-2">USER_TYPE: SELLER | ACCESS_LEVEL: PREMIUM</div>
            <h3 class="text-h3 mb-4" style="font-family: 'Orbitron', sans-serif; color: #ff2e97;">
              &gt; SELLERS_
            </h3>
            <p class="text-body-1 mb-4" style="font-family: 'JetBrains Mono', monospace; line-height: 1.8;">
              // List inventory instantly<br>
              // Reach verified buyers<br>
              // Fair market pricing<br>
              // Zero speculation fees
            </p>
            <v-btn
              size="large"
              color="secondary"
              variant="flat"
              :to="status === 'authenticated' ? '/listings/new' : '/auth/signup'"
              class="neon-border"
              style="font-family: 'JetBrains Mono', monospace;"
            >
              ◆ INITIALIZE ACCOUNT
            </v-btn>
          </div>
        </v-col>
      </v-row>
    </v-container>
  </div>
</template>

<script setup lang="ts">
import { useListingsStore } from '~/stores/listings'

const { data: session, status } = useAuth()
const listingsStore = useListingsStore()

const { listings, loading } = storeToRefs(listingsStore)

const features = [
  {
    title: 'DYNAMIC PRICING',
    description:
      '> Real-time market analysis | Supply/demand algorithms | Zero speculation overhead',
    icon: 'mdi-chart-line',
    code: 'PRICE_ENGINE',
    status: 'OPERATIONAL',
  },
  {
    title: 'SECURE PROTOCOL',
    description:
      '> Encrypted transactions | Verified identities | Multi-layer protection systems',
    icon: 'mdi-shield-check',
    code: 'SEC_LAYER',
    status: 'ACTIVE',
  },
  {
    title: 'NETWORK ACCESS',
    description:
      '> Global collector database | Real-time discovery | Cross-platform synchronization',
    icon: 'mdi-account-group',
    code: 'NET_CORE',
    status: 'CONNECTED',
  },
]

onMounted(() => {
  listingsStore.fetchListings({ status: 'active' })
})
</script>
