export interface User {
  id: number
  phone: string
  email?: string
  first_name: string
  last_name: string
  role: 'client' | 'worker'
  avatar?: string
  is_verified: boolean
  is_active: boolean
  rating: number
  total_reviews: number
  created_at: string
}

export interface WorkerProfile {
  id: number
  user: number
  specializations: number[]
  bio: string
  experience_years: number
  service_radius_km: number
  certificates: any[]
  location?: {
    type: string
    coordinates: [number, number]
  }
  is_available: boolean
  cancellation_count: number
  cancellation_rate: number
}

export interface ClientProfile {
  id: number
  user: number
  location?: {
    type: string
    coordinates: [number, number]
  }
  address: string
}

export interface Category {
  id: number
  name: string
  slug: string
  icon: string
  description: string
  is_active: boolean
}

export type TaskDifficulty = 'easy' | 'medium' | 'hard' | 'very_hard'

export type TaskStatus =
  | 'open'
  | 'worker_selected'
  | 'worker_on_way'
  | 'in_progress'
  | 'photo_uploaded'
  | 'completed'
  | 'reopen'
  | 'disputed'
  | 'cancelled'
  | 'expired'

export interface Task {
  id: number
  client: User
  title: string
  description: string
  category: Category
  difficulty: TaskDifficulty
  location: {
    type: string
    coordinates: [number, number]
  }
  address_detail: string
  price_min: number
  price_max: number
  scheduled_date?: string
  scheduled_time?: string
  estimated_duration: number
  status: TaskStatus
  selected_worker?: User
  previous_worker_cancelled: boolean
  cancellation_reason?: string
  expires_at: string
  worker_departed_at?: string
  worker_arrived_at?: string
  work_started_at?: string
  work_finished_at?: string
  photo_uploaded_at?: string
  client_confirmed_at?: string
  created_at: string
  updated_at: string
  images?: TaskImage[]
}

export interface TaskImage {
  id: number
  task: number
  image: string
  type: 'before' | 'after'
  uploaded_by: number
  uploaded_at: string
}

export type OfferStatus = 'pending' | 'accepted' | 'rejected' | 'expired' | 'withdrawn'

export interface Offer {
  id: number
  task: number
  worker: User
  price: number
  message: string
  available_date: string
  available_time: string
  status: OfferStatus
  created_at: string
  expires_at: string
}

export interface Rating {
  id: number
  task: number
  reviewer: User
  reviewee: User
  score: number
  comment: string
  created_at: string
}

export interface ChatRoom {
  id: number
  task: number
  participants: number[]
  created_at: string
  updated_at: string
}

export interface Message {
  id: number
  room: number
  sender: User
  content: string
  file?: string
  is_read: boolean
  created_at: string
}

export interface Notification {
  id: number
  user: number
  type: string
  title: string
  message: string
  data: any
  is_read: boolean
  created_at: string
}

export interface Payment {
  id: number
  task: number
  client: number
  worker: number
  amount: number
  platform_fee: number
  worker_amount: number
  payment_method: 'card' | 'cash' | 'wallet'
  status: 'pending' | 'processing' | 'completed' | 'failed' | 'refunded'
  transaction_id: string
  created_at: string
  completed_at?: string
}
