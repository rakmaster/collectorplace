import { defineStore } from 'pinia'

interface Item {
  _id: string
  name: string
  description?: string
  category?: string
}

export const useItemsStore = defineStore('items', {
  state: () => ({
    items: [] as Item[],
    loading: false,
    error: null as string | null,
  }),

  getters: {
    getItemById: (state) => (id: string) => {
      return state.items.find(item => item._id === id)
    },
    itemsByCategory: (state) => (category: string) => {
      return state.items.filter(item => item.category === category)
    },
  },

  actions: {
    async fetchItems() {
      this.loading = true
      this.error = null
      try {
        const response = await $fetch<Item[]>('/api/items/')
        this.items = response
      } catch (err) {
        this.error = 'Failed to fetch items'
        console.error(err)
      } finally {
        this.loading = false
      }
    },

    async createItem(item: Omit<Item, '_id'>) {
      this.loading = true
      this.error = null
      try {
        const newItem = await $fetch<Item>('/api/items/', {
          method: 'POST',
          body: item,
        })
        this.items.push(newItem)
        return newItem
      } catch (err) {
        this.error = 'Failed to create item'
        console.error(err)
        throw err
      } finally {
        this.loading = false
      }
    },

    async deleteItem(id: string) {
      this.loading = true
      this.error = null
      try {
        await $fetch(`/api/items/${id}`, {
          method: 'DELETE',
        })
        this.items = this.items.filter(item => item._id !== id)
      } catch (err) {
        this.error = 'Failed to delete item'
        console.error(err)
        throw err
      } finally {
        this.loading = false
      }
    },
  },
})
