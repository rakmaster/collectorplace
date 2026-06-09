import { defineStore } from 'pinia'

export interface Listing {
  id: string
  title: string
  description?: string
  category: string
  condition: string
  price: number
  quantity: number
  images: string[]
  tags: string[]
  seller_id: string
  seller_name?: string
  status: string
  views: number
  favorites: number
  created_at: string
  updated_at: string
}

export interface ListingFilters {
  category?: string
  status?: string
  min_price?: number
  max_price?: number
  search?: string
}

export const useListingsStore = defineStore('listings', {
  state: () => ({
    listings: [] as Listing[],
    currentListing: null as Listing | null,
    userListings: [] as Listing[],
    loading: false,
    error: null as string | null,
  }),

  getters: {
    getListingById: state => (id: string) => {
      return state.listings.find(listing => listing.id === id)
    },
    listingsByCategory: state => (category: string) => {
      return state.listings.filter(listing => listing.category === category)
    },
    activeListings: state => {
      return state.listings.filter(listing => listing.status === 'active')
    },
  },

  actions: {
    async fetchListings(filters?: ListingFilters) {
      this.loading = true
      this.error = null
      try {
        const params = new URLSearchParams()
        if (filters?.category) params.append('category', filters.category)
        if (filters?.status) params.append('status', filters.status)
        if (filters?.min_price) params.append('min_price', filters.min_price.toString())
        if (filters?.max_price) params.append('max_price', filters.max_price.toString())
        if (filters?.search) params.append('search', filters.search)

        const response = await $fetch<Listing[]>(`/api/listings/?${params.toString()}`)
        this.listings = response
      } catch (err) {
        this.error = 'Failed to fetch listings'
        console.error(err)
      } finally {
        this.loading = false
      }
    },

    async fetchListing(id: string) {
      this.loading = true
      this.error = null
      try {
        const response = await $fetch<Listing>(`/api/listings/${id}`)
        this.currentListing = response
        return response
      } catch (err) {
        this.error = 'Failed to fetch listing'
        console.error(err)
        throw err
      } finally {
        this.loading = false
      }
    },

    async createListing(listing: Partial<Listing>, userId: string) {
      this.loading = true
      this.error = null
      try {
        const response = await $fetch<Listing>('/api/listings/', {
          method: 'POST',
          params: { user_id: userId },
          body: listing,
        })
        this.listings.unshift(response)
        return response
      } catch (err) {
        this.error = 'Failed to create listing'
        console.error(err)
        throw err
      } finally {
        this.loading = false
      }
    },

    async updateListing(id: string, updates: Partial<Listing>, userId: string) {
      this.loading = true
      this.error = null
      try {
        const response = await $fetch<Listing>(`/api/listings/${id}`, {
          method: 'PATCH',
          params: { user_id: userId },
          body: updates,
        })
        const index = this.listings.findIndex(l => l.id === id)
        if (index !== -1) {
          this.listings[index] = response
        }
        if (this.currentListing?.id === id) {
          this.currentListing = response
        }
        return response
      } catch (err) {
        this.error = 'Failed to update listing'
        console.error(err)
        throw err
      } finally {
        this.loading = false
      }
    },

    async deleteListing(id: string, userId: string) {
      this.loading = true
      this.error = null
      try {
        await $fetch(`/api/listings/${id}`, {
          method: 'DELETE',
          params: { user_id: userId },
        })
        this.listings = this.listings.filter(l => l.id !== id)
        this.userListings = this.userListings.filter(l => l.id !== id)
      } catch (err) {
        this.error = 'Failed to delete listing'
        console.error(err)
        throw err
      } finally {
        this.loading = false
      }
    },

    async fetchUserListings(userId: string) {
      this.loading = true
      this.error = null
      try {
        const response = await $fetch<Listing[]>(`/api/listings/user/${userId}`)
        this.userListings = response
      } catch (err) {
        this.error = 'Failed to fetch user listings'
        console.error(err)
      } finally {
        this.loading = false
      }
    },
  },
})
