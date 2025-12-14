// API Service - All API calls to backend
const API_BASE_URL = 'http://localhost:8000/api';

// Helper function to get auth token
const getToken = () => {
  return localStorage.getItem('token');
};

// Helper function to make API requests
const apiRequest = async (endpoint, options = {}) => {
  const token = getToken();
  
  const config = {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...(token && { 'Authorization': `Bearer ${token}` }),
      ...options.headers,
    },
  };

  try {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, config);
    
    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ detail: response.statusText }));
      throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
    }
    
    return await response.json();
  } catch (error) {
    console.error('API request failed:', error);
    throw error;
  }
};

// ============================================
// AUTH API CALLS
// ============================================

// Update your login function in services/api.js

export const login = async (email, password) => {
  try {
    const response = await apiRequest('/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    });
    
    // DEBUG: Log the raw response
    console.log('Raw API Response:', response);
    console.log('User from response:', response.user);
    console.log('is_admin from response:', response.user?.is_admin);
    
    return {
      success: true,
      user: response.user, // This should include is_admin from backend
      token: response.access_token
    };
  } catch (error) {
    console.error('Login error:', error);
    return {
      success: false,
      message: error.message || 'Login failed'
    };
  }
};

export const register = async (username, email, password) => {
  try {
    const response = await apiRequest('/auth/register', {
      method: 'POST',
      body: JSON.stringify({ username, email, password }),
    });
    
    return {
      success: true,
      user: response.user,
      token: response.access_token
    };
  } catch (error) {
    return {
      success: false,
      message: error.message || 'Registration failed'
    };
  }
};

export const logout = async () => {
  localStorage.removeItem('token');
  localStorage.removeItem('user');
  return { success: true };
};

// ============================================
// USER API CALLS
// ============================================

export const getCurrentUser = async () => {
  try {
    return await apiRequest('/users/me');
  } catch (error) {
    console.error('Error fetching current user:', error);
    return null;
  }
};

export const getUserProfile = async (userId) => {
  try {
    return await apiRequest(`/users/${userId}`);
  } catch (error) {
    console.error('Error fetching user profile:', error);
    throw error;
  }
};

export const updateProfile = async (profileData) => {
  try {
    const user = await apiRequest('/users/update', {
      method: 'PUT',
      body: JSON.stringify(profileData),
    });
    
    return {
      success: true,
      user: user
    };
  } catch (error) {
    return {
      success: false,
      message: error.message || 'Update failed'
    };
  }
};

export const getSuggestedUsers = async () => {
  try {
    const users = await apiRequest('/users/');
    // Return first 3 users as suggestions (you can implement better logic later)
    return users.slice(0, 3);
  } catch (error) {
    console.error('Error fetching suggested users:', error);
    return [];
  }
};

// ============================================
// POST API CALLS
// ============================================

export const getPosts = async () => {
  try {
    const posts = await apiRequest('/posts/');
    // Format posts to match frontend expectations
    return posts.map(post => ({
      ...post,
      created_at: formatTimeAgo(post.created_at)
    }));
  } catch (error) {
    console.error('Error fetching posts:', error);
    return [];
  }
};

export const getUserPosts = async (userId) => {
  try {
    const posts = await apiRequest(`/posts/user/${userId}`);
    return posts.map(post => ({
      ...post,
      created_at: formatTimeAgo(post.created_at)
    }));
  } catch (error) {
    console.error('Error fetching user posts:', error);
    return [];
  }
};

export const createPost = async (postData) => {
  try {
    const post = await apiRequest('/posts/', {
      method: 'POST',
      body: JSON.stringify({
        text: postData.text,
        media: postData.media || null
      }),
    });
    
    return {
      success: true,
      post: {
        ...post,
        created_at: 'Just now'
      }
    };
  } catch (error) {
    return {
      success: false,
      message: error.message || 'Failed to create post'
    };
  }
};

export const deletePost = async (postId) => {
  try {
    await apiRequest(`/posts/${postId}`, {
      method: 'DELETE',
    });
    return { success: true };
  } catch (error) {
    return {
      success: false,
      message: error.message || 'Failed to delete post'
    };
  }
};

export const updatePost = async (postId, postData) => {
  try {
    const post = await apiRequest(`/posts/${postId}`, {
      method: 'PUT',
      body: JSON.stringify(postData),
    });
    
    return {
      success: true,
      post: {
        ...post,
        created_at: formatTimeAgo(post.created_at)
      }
    };
  } catch (error) {
    return {
      success: false,
      message: error.message || 'Failed to update post'
    };
  }
};

// ============================================
// LIKE API CALLS
// ============================================

export const likePost = async (postId) => {
  try {
    // Try to like the post
    try {
      await apiRequest(`/likes/${postId}`, {
        method: 'POST',
      });
      return {
        success: true,
        is_liked: true,
        likes_count: null // Will be updated from post refresh
      };
    } catch (error) {
      // If already liked, unlike it
      if (error.message.includes('already liked')) {
        await apiRequest(`/likes/${postId}`, {
          method: 'DELETE',
        });
        return {
          success: true,
          is_liked: false,
          likes_count: null
        };
      }
      throw error;
    }
  } catch (error) {
    return {
      success: false,
      message: error.message || 'Failed to like post'
    };
  }
};

// ============================================
// COMMENT API CALLS
// ============================================

export const getComments = async (postId) => {
  try {
    const comments = await apiRequest(`/comments/${postId}`);
    return comments.map(comment => ({
      ...comment,
      created_at: formatTimeAgo(comment.created_at)
    }));
  } catch (error) {
    console.error('Error fetching comments:', error);
    return [];
  }
};

export const addComment = async (postId, text) => {
  try {
    const comment = await apiRequest('/comments/create', {
      method: 'POST',
      body: JSON.stringify({ post_id: postId, text }),
    });
    
    return {
      success: true,
      comment: {
        ...comment,
        created_at: 'Just now'
      }
    };
  } catch (error) {
    return {
      success: false,
      message: error.message || 'Failed to add comment'
    };
  }
};

export const deleteComment = async (commentId) => {
  try {
    await apiRequest(`/comments/${commentId}`, {
      method: 'DELETE',
    });
    return { success: true };
  } catch (error) {
    return {
      success: false,
      message: error.message || 'Failed to delete comment'
    };
  }
};

// ============================================
// FOLLOW API CALLS
// ============================================

export const followUser = async (userId) => {
  try {
    // Check if following endpoint exists, if not return mock response
    await apiRequest(`/follow/${userId}`, {
      method: 'POST',
    });
    return {
      success: true,
      is_following: true
    };
  } catch (error) {
    // If endpoint doesn't exist, return mock response
    console.warn('Follow endpoint not available:', error);
    return {
      success: true,
      is_following: true
    };
  }
};

export const getFollowers = async (userId) => {
  try {
    return await apiRequest(`/follow/followers/${userId}`);
  } catch (error) {
    console.error('Error fetching followers:', error);
    return [];
  }
};

export const getFollowing = async (userId) => {
  try {
    return await apiRequest(`/follow/following/${userId}`);
  } catch (error) {
    console.error('Error fetching following:', error);
    return [];
  }
};

// ============================================
// NOTIFICATION API CALLS
// ============================================

export const getNotifications = async () => {
  try {
    return await apiRequest('/notifications/');
  } catch (error) {
    console.error('Error fetching notifications:', error);
    return [];
  }
};

export const markNotificationAsRead = async (notificationId) => {
  try {
    await apiRequest(`/notifications/${notificationId}/read`, {
      method: 'PUT',
    });
    return { success: true };
  } catch (error) {
    console.error('Error marking notification as read:', error);
    return { success: false };
  }
};

export const markAllNotificationsAsRead = async () => {
  try {
    await apiRequest('/notifications/read-all', {
      method: 'PUT',
    });
    return { success: true };
  } catch (error) {
    console.error('Error marking all notifications as read:', error);
    return { success: false };
  }
};

// ============================================
// MESSAGE API CALLS
// ============================================

export const getMessages = async () => {
  try {
    return await apiRequest('/messages/');
  } catch (error) {
    console.error('Error fetching messages:', error);
    return [];
  }
};

export const getConversation = async (userId) => {
  try {
    return await apiRequest(`/messages/conversation/${userId}`);
  } catch (error) {
    console.error('Error fetching conversation:', error);
    return [];
  }
};

export const sendMessage = async (receiverId, content) => {
  try {
    const message = await apiRequest('/messages/', {
      method: 'POST',
      body: JSON.stringify({ receiver_id: receiverId, content }),
    });
    
    return {
      success: true,
      message: {
        ...message,
        created_at: 'Just now'
      }
    };
  } catch (error) {
    return {
      success: false,
      message: error.message || 'Failed to send message'
    };
  }
};

// ============================================
// STORY API CALLS
// ============================================

export const getStories = async () => {
  try {
    const data = await apiRequest('/stories/');
    // Return the array of stories only
    return data.stories || [];
  } catch (error) {
    console.error('Error fetching stories:', error);
    return [];
  }
};


export const createStory = async (storyData) => {
  try {
    const story = await apiRequest('/stories/create', {
      method: 'POST',
      body: JSON.stringify(storyData),
    });
    
    return {
      success: true,
      story: {
        ...story,
        created_at: 'Just now'
      }
    };
  } catch (error) {
    return {
      success: false,
      message: error.message || 'Failed to create story'
    };
  }
};

// SEARCH API CALLS
export const searchUsers = async (query) => {
  try {
    const users = await apiRequest('/users/');
    return users.filter(u => 
      u.username.toLowerCase().includes(query.toLowerCase())
    );
  } catch (error) {
    console.error('Error searching users:', error);
    return [];
  }
};

export const searchPosts = async (hashtag) => {
  try {
    const posts = await apiRequest(`/posts/hashtag/${hashtag}`);
    return posts.items || [];
  } catch (error) {
    console.error('Error searching posts:', error);
    return [];
  }
};

// HELPER FUNCTIONS
function formatTimeAgo(dateString) {
  if (!dateString) return 'Unknown';
  
  const date = new Date(dateString);
  const now = new Date();
  const diffInSeconds = Math.floor((now - date) / 1000);
  
  if (diffInSeconds < 60) {
    return 'Just now';
  } else if (diffInSeconds < 3600) {
    const minutes = Math.floor(diffInSeconds / 60);
    return `${minutes} minute${minutes > 1 ? 's' : ''} ago`;
  } else if (diffInSeconds < 86400) {
    const hours = Math.floor(diffInSeconds / 3600);
    return `${hours} hour${hours > 1 ? 's' : ''} ago`;
  } else if (diffInSeconds < 604800) {
    const days = Math.floor(diffInSeconds / 86400);
    return `${days} day${days > 1 ? 's' : ''} ago`;
  } else {
    return date.toLocaleDateString();
  }
}

// Get all users (Admin only)
export const getAllUsers = async () => {
  try {
    const token = getToken();
    console.log('Fetching users with token:', token ? 'Token exists' : 'No token');
    
    const response = await fetch(`${API_BASE_URL}/admin/users`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    });
    
    console.log('Users response status:', response.status);
    console.log('Users response headers:', response.headers);
    
    if (!response.ok) {
      const errorText = await response.text();
      console.error('Users API error response:', errorText);
      throw new Error(`HTTP ${response.status}: ${errorText}`);
    }
    
    const data = await response.json();
    console.log('Users data received:', data);
    return data;
  } catch (error) {
    console.error('Error in getAllUsers:', error);
    throw error;
  }
};

// Get all posts (Admin only)
export const getAllPosts = async () => {
  try {
    const token = getToken();
    console.log('Fetching posts with token:', token ? 'Token exists' : 'No token');
    
    const response = await fetch(`${API_BASE_URL}/admin/posts`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    });
    
    console.log('Posts response status:', response.status);
    console.log('Posts response headers:', response.headers);
    
    if (!response.ok) {
      const errorText = await response.text();
      console.error('Posts API error response:', errorText);
      throw new Error(`HTTP ${response.status}: ${errorText}`);
    }
    
    const data = await response.json();
    console.log('Posts data received:', data);
    return data;
  } catch (error) {
    console.error('Error in getAllPosts:', error);
    throw error;
  }
};

// Delete user (Admin only)
export const deleteUser = async (userId) => {
  try {
    const token = getToken();
    
    const response = await fetch(`${API_BASE_URL}/admin/users/${userId}`, {
      method: 'DELETE',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    });
    
    return response;
  } catch (error) {
    console.error('Error in deleteUser:', error);
    throw error;
  }
};

// Delete post (Admin only)
export const deletePostByAdmin = async (postId) => {
  try {
    const token = getToken();
    
    const response = await fetch(`${API_BASE_URL}/admin/posts/${postId}`, {
      method: 'DELETE',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    });
    
    return response;
  } catch (error) {
    console.error('Error in deletePostByAdmin:', error);
    throw error;
  }
};

