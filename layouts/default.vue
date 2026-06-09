<template>
  <v-app>
    <v-app-bar color="surface" elevation="0" style="border-bottom: 2px solid #00f0ff;">
      <v-app-bar-nav-icon variant="text" @click.stop="drawer = !drawer" color="primary"></v-app-bar-nav-icon>
      
      <v-toolbar-title>
        <NuxtLink to="/" class="text-decoration-none" style="font-family: 'Orbitron', sans-serif; font-weight: 900; font-size: 1.25rem; color: #00f0ff; text-shadow: 0 0 10px #00f0ff;">
          COLLECTOR//PLACE
        </NuxtLink>
      </v-toolbar-title>
      
      <div class="micro-text mx-4" style="opacity: 0.7;">v{{ config.public.appVersion }} | ONLINE</div>

      <v-spacer></v-spacer>

      <v-text-field
        v-model="searchQuery"
        density="compact"
        variant="outlined"
        placeholder="> search_inventory..."
        prepend-inner-icon="mdi-magnify"
        single-line
        hide-details
        class="mr-4"
        style="max-width: 400px; font-family: 'JetBrains Mono', monospace; border-color: #00f0ff;"
        color="primary"
        @keyup.enter="handleSearch"
      ></v-text-field>

      <v-btn
        v-if="!status || status === 'unauthenticated'"
        to="/auth/signin"
        variant="outlined"
        color="primary"
        class="mr-2"
        style="font-family: 'JetBrains Mono', monospace; font-size: 0.875rem;"
      >
        ▶ LOGIN
      </v-btn>

      <v-menu v-else>
        <template #activator="{ props }">
          <div class="status-indicator" v-bind="props" style="cursor: pointer;">
            {{ session?.user?.name || session?.user?.email }}
          </div>
        </template>
        <v-list style="background: #141b3d; border: 2px solid #00f0ff;">
          <v-list-item style="font-family: 'JetBrains Mono', monospace; border-left: 3px solid #39ff14;">
            <v-list-item-title style="color: #00f0ff;">{{ session?.user?.name || session?.user?.email }}</v-list-item-title>
            <v-list-item-subtitle class="micro-text">USER_ID: {{ session?.user?.id?.substring(0, 8) }}</v-list-item-subtitle>
          </v-list-item>
          <v-divider style="border-color: #00f0ff;"></v-divider>
          <v-list-item to="/dashboard" style="font-family: 'JetBrains Mono', monospace;">
            <template #prepend>
              <span style="color: #00f0ff; margin-right: 8px;">▶</span>
            </template>
            <v-list-item-title style="color: #e0e7ff;">Dashboard</v-list-item-title>
          </v-list-item>
          <v-list-item to="/dashboard/listings" style="font-family: 'JetBrains Mono', monospace;">
            <template #prepend>
              <span style="color: #00f0ff; margin-right: 8px;">▶</span>
            </template>
            <v-list-item-title style="color: #e0e7ff;">My Listings</v-list-item-title>
          </v-list-item>
          <v-list-item @click="handleSignOut" style="font-family: 'JetBrains Mono', monospace; border-top: 1px solid #00f0ff;">
            <template #prepend>
              <span style="color: #ff3864; margin-right: 8px;">◆</span>
            </template>
            <v-list-item-title style="color: #ff3864;">LOGOUT</v-list-item-title>
          </v-list-item>
        </v-list>
      </v-menu>
    </v-app-bar>

    <v-navigation-drawer v-model="drawer" temporary>
      <v-list>
        <v-list-item prepend-icon="mdi-home" title="Home" to="/"></v-list-item>
        <v-list-item prepend-icon="mdi-shopping" title="Browse" to="/browse"></v-list-item>
        
        <v-divider class="my-2"></v-divider>
        
        <v-list-subheader>Categories</v-list-subheader>
        <v-list-item
          v-for="category in categories"
          :key="category.value"
          :prepend-icon="category.icon"
          :title="category.label"
          :to="`/browse?category=${category.value}`"
        ></v-list-item>
        
        <v-divider class="my-2"></v-divider>
        
        <v-list-item
          v-if="status === 'authenticated'"
          prepend-icon="mdi-plus-circle"
          title="Create Listing"
          to="/listings/new"
        ></v-list-item>
      </v-list>
    </v-navigation-drawer>

    <v-main>
      <slot />
    </v-main>

    <v-footer app>
      <v-container>
        <v-row>
          <v-col cols="12" class="text-center">
            <p class="text-body-2">
              © {{ new Date().getFullYear() }} CollectorPlace. All rights reserved.
            </p>
          </v-col>
        </v-row>
      </v-container>
    </v-footer>
  </v-app>
</template>

<script setup lang="ts">
const config = useRuntimeConfig()
const { data: session, status, signOut } = useAuth()
const router = useRouter()

const drawer = ref(false)
const searchQuery = ref('')

const categories = [
  { label: 'Comics', value: 'comics', icon: 'mdi-book-open-variant' },
  { label: 'Posters', value: 'posters', icon: 'mdi-image' },
  { label: 'Toys', value: 'toys', icon: 'mdi-toy-brick' },
  { label: 'Trading Cards', value: 'trading_cards', icon: 'mdi-cards' },
  { label: 'Game Cards', value: 'game_cards', icon: 'mdi-cards-playing' },
]

const handleSearch = () => {
  if (searchQuery.value.trim()) {
    router.push(`/browse?search=${encodeURIComponent(searchQuery.value)}`)
  }
}

const handleSignOut = async () => {
  await signOut({ callbackUrl: '/' })
}
</script>
