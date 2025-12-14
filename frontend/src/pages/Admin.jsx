import React, { useState, useEffect } from 'react';
import { Users, FileText, Trash2, AlertCircle, Search, RefreshCw } from 'lucide-react';
import { getAllUsers, getAllPosts, deleteUser, deletePostByAdmin } from '../services/api';

const AdminDashboard = ({ currentUser }) => {
  const [users, setUsers] = useState([]);
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('users');
  const [searchTerm, setSearchTerm] = useState('');
  const [deleteConfirm, setDeleteConfirm] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadAdminData();
  }, []);

  const loadAdminData = async () => {
    try {
      setLoading(true);
      setError(null);
      
      console.log('Fetching admin data...');
      
      const [usersData, postsData] = await Promise.all([
        getAllUsers(),
        getAllPosts()
      ]);
      
      console.log('Users data:', usersData);
      console.log('Posts data:', postsData);
      
      // Handle different response formats
      const usersArray = Array.isArray(usersData) ? usersData : [];
      const postsArray = Array.isArray(postsData) ? postsData : [];
      
      setUsers(usersArray);
      setPosts(postsArray);
      
      if (usersArray.length === 0 && postsArray.length === 0) {
        console.warn('No data returned from API');
      }
    } catch (error) {
      console.error('Error loading admin data:', error);
      setError('Failed to load admin data. Please check console for details.');
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteUser = async (userId) => {
    try {
      const response = await deleteUser(userId);
      
      if (response.ok) {
        setUsers(users.filter(user => user.user_id !== userId));
        setDeleteConfirm(null);
        // Reload data to refresh stats
        loadAdminData();
      } else {
        const errorData = await response.json().catch(() => ({}));
        alert(`Failed to delete user: ${errorData.detail || 'Unknown error'}`);
      }
    } catch (error) {
      console.error('Error deleting user:', error);
      alert('Error deleting user. Please try again.');
    }
  };

  const handleDeletePost = async (postId) => {
    try {
      const response = await deletePostByAdmin(postId);

      if (response.ok) {
        setPosts(posts.filter(post => post.post_id !== postId));
        setDeleteConfirm(null);
        // Reload data to refresh stats
        loadAdminData();
      } else {
        const errorData = await response.json().catch(() => ({}));
        alert(`Failed to delete post: ${errorData.detail || 'Unknown error'}`);
      }
    } catch (error) {
      console.error('Error deleting post:', error);
      alert('Error deleting post. Please try again.');
    }
  };

  const filteredUsers = users.filter(user => 
    user.username?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    user.email?.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const filteredPosts = posts.filter(post =>
    post.content?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    post.text?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    post.user?.username?.toLowerCase().includes(searchTerm.toLowerCase())
  );

  if (loading) {
    return (
      <div className="min-h-[calc(100vh-60px)] bg-dark-bg flex items-center justify-center">
        <div className="text-slate-500 text-sm">Loading admin dashboard...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-[calc(100vh-60px)] bg-dark-bg flex items-center justify-center">
        <div className="bg-dark-card border border-red-500/20 rounded-xl p-6 max-w-md">
          <AlertCircle className="text-red-500 mx-auto mb-4" size={48} />
          <h3 className="text-lg font-semibold text-slate-50 mb-2 text-center">Error Loading Data</h3>
          <p className="text-slate-400 text-center mb-4">{error}</p>
          <button
            onClick={loadAdminData}
            className="w-full py-2 bg-primary text-white rounded-lg hover:bg-primary-hover transition-colors"
          >
            Retry
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-[calc(100vh-60px)] bg-dark-bg">
      <div className="max-w-[1400px] mx-auto p-6">
        
        {/* Header */}
        <div className="mb-6">
          <h1 className="text-3xl font-bold text-slate-50 mb-2">Admin Dashboard</h1>
          <p className="text-slate-400">Welcome back, {currentUser?.username}</p>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <div className="bg-dark-card border border-dark-border rounded-xl p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-slate-400 text-sm mb-1">Total Users</p>
                <p className="text-3xl font-bold text-slate-50">{users.length}</p>
              </div>
              <div className="w-12 h-12 bg-blue-500/10 rounded-lg flex items-center justify-center">
                <Users className="text-blue-500" size={24} />
              </div>
            </div>
          </div>

          <div className="bg-dark-card border border-dark-border rounded-xl p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-slate-400 text-sm mb-1">Total Posts</p>
                <p className="text-3xl font-bold text-slate-50">{posts.length}</p>
              </div>
              <div className="w-12 h-12 bg-purple-500/10 rounded-lg flex items-center justify-center">
                <FileText className="text-purple-500" size={24} />
              </div>
            </div>
          </div>

          <div className="bg-dark-card border border-dark-border rounded-xl p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-slate-400 text-sm mb-1">Active Users</p>
                <p className="text-3xl font-bold text-slate-50">
                  {users.filter(u => u.is_active).length}
                </p>
              </div>
              <div className="w-12 h-12 bg-green-500/10 rounded-lg flex items-center justify-center">
                <AlertCircle className="text-green-500" size={24} />
              </div>
            </div>
          </div>
        </div>

        {/* Main Content */}
        <div className="bg-dark-card border border-dark-border rounded-xl">
          
          {/* Tabs & Search */}
          <div className="p-4 border-b border-dark-border">
            <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
              <div className="flex gap-2">
                <button
                  onClick={() => setActiveTab('users')}
                  className={`px-4 py-2 rounded-lg font-medium transition-colors ${
                    activeTab === 'users'
                      ? 'bg-primary text-white'
                      : 'text-slate-400 hover:text-slate-50 hover:bg-dark-bg'
                  }`}
                >
                  Users ({users.length})
                </button>
                <button
                  onClick={() => setActiveTab('posts')}
                  className={`px-4 py-2 rounded-lg font-medium transition-colors ${
                    activeTab === 'posts'
                      ? 'bg-primary text-white'
                      : 'text-slate-400 hover:text-slate-50 hover:bg-dark-bg'
                  }`}
                >
                  Posts ({posts.length})
                </button>
              </div>

              <div className="flex gap-2 w-full sm:w-auto">
                <div className="relative flex-1 sm:flex-initial">
                  <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-500" size={18} />
                  <input
                    type="text"
                    placeholder={`Search ${activeTab}...`}
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    className="w-full sm:w-64 pl-10 pr-4 py-2 bg-dark-bg border border-dark-border rounded-lg text-slate-50 text-sm focus:outline-none focus:border-primary transition-colors"
                  />
                </div>
                <button
                  onClick={loadAdminData}
                  className="p-2 bg-dark-bg border border-dark-border rounded-lg hover:border-primary transition-colors"
                  title="Refresh data"
                >
                  <RefreshCw size={18} className="text-slate-400" />
                </button>
              </div>
            </div>
          </div>

          {/* Users Table */}
          {activeTab === 'users' && (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-dark-border">
                    <th className="text-left p-4 text-sm font-semibold text-slate-400">User</th>
                    <th className="text-left p-4 text-sm font-semibold text-slate-400">Email</th>
                    <th className="text-left p-4 text-sm font-semibold text-slate-400">Joined</th>
                    <th className="text-left p-4 text-sm font-semibold text-slate-400">Status</th>
                    <th className="text-right p-4 text-sm font-semibold text-slate-400">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredUsers.length === 0 ? (
                    <tr>
                      <td colSpan="5" className="p-8 text-center text-slate-500">
                        {users.length === 0 ? 'No users found in database' : 'No users match your search'}
                      </td>
                    </tr>
                  ) : (
                    filteredUsers.map(user => (
                      <tr key={user.user_id} className="border-b border-dark-border hover:bg-dark-bg transition-colors">
                        <td className="p-4">
                          <div className="flex items-center gap-3">
                            <div className="w-10 h-10 rounded-full bg-gradient-to-br from-primary to-purple-500 flex items-center justify-center text-white font-semibold text-sm">
                              {user.username?.charAt(0).toUpperCase()}
                            </div>
                            <div>
                              <p className="text-slate-50 font-medium">{user.username}</p>
                              <p className="text-slate-500 text-xs">ID: {user.user_id}</p>
                            </div>
                          </div>
                        </td>
                        <td className="p-4 text-slate-400 text-sm">{user.email}</td>
                        <td className="p-4 text-slate-400 text-sm">
                          {user.created_at ? new Date(user.created_at).toLocaleDateString() : 'N/A'}
                        </td>
                        <td className="p-4">
                          <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                            user.is_active 
                              ? 'bg-green-500/10 text-green-500' 
                              : 'bg-red-500/10 text-red-500'
                          }`}>
                            {user.is_active ? 'Active' : 'Inactive'}
                          </span>
                        </td>
                        <td className="p-4 text-right">
                          <button
                            onClick={() => setDeleteConfirm({ type: 'user', id: user.user_id, name: user.username })}
                            className="p-2 text-red-500 hover:bg-red-500/10 rounded-lg transition-colors"
                            disabled={user.user_id === currentUser?.user_id}
                            title={user.user_id === currentUser?.user_id ? "You cannot delete yourself" : "Delete user"}
                          >
                            <Trash2 size={18} />
                          </button>
                        </td>
                      </tr>
                    ))
                  )}
                </tbody>
              </table>
            </div>
          )}

          {/* Posts Table */}
          {activeTab === 'posts' && (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-dark-border">
                    <th className="text-left p-4 text-sm font-semibold text-slate-400">Post</th>
                    <th className="text-left p-4 text-sm font-semibold text-slate-400">Author</th>
                    <th className="text-left p-4 text-sm font-semibold text-slate-400">Created</th>
                    <th className="text-left p-4 text-sm font-semibold text-slate-400">Engagement</th>
                    <th className="text-right p-4 text-sm font-semibold text-slate-400">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredPosts.length === 0 ? (
                    <tr>
                      <td colSpan="5" className="p-8 text-center text-slate-500">
                        {posts.length === 0 ? 'No posts found in database' : 'No posts match your search'}
                      </td>
                    </tr>
                  ) : (
                    filteredPosts.map(post => (
                      <tr key={post.post_id} className="border-b border-dark-border hover:bg-dark-bg transition-colors">
                        <td className="p-4 max-w-md">
                          <p className="text-slate-50 text-sm line-clamp-2">
                            {post.content || post.text || 'No content'}
                          </p>
                          <p className="text-slate-500 text-xs mt-1">ID: {post.post_id}</p>
                        </td>
                        <td className="p-4">
                          <p className="text-slate-400 text-sm">{post.user?.username || post.username || 'Unknown'}</p>
                        </td>
                        <td className="p-4 text-slate-400 text-sm">
                          {post.created_at ? new Date(post.created_at).toLocaleDateString() : 'N/A'}
                        </td>
                        <td className="p-4">
                          <div className="flex gap-3 text-xs text-slate-500">
                            <span>❤️ {post.likes_count || 0}</span>
                            <span>💬 {post.comments_count || 0}</span>
                          </div>
                        </td>
                        <td className="p-4 text-right">
                          <button
                            onClick={() => setDeleteConfirm({ type: 'post', id: post.post_id, name: `Post ${post.post_id}` })}
                            className="p-2 text-red-500 hover:bg-red-500/10 rounded-lg transition-colors"
                          >
                            <Trash2 size={18} />
                          </button>
                        </td>
                      </tr>
                    ))
                  )}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>

      {/* Delete Confirmation Modal */}
      {deleteConfirm && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <div className="bg-dark-card border border-dark-border rounded-xl p-6 max-w-md w-full">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-12 h-12 bg-red-500/10 rounded-full flex items-center justify-center">
                <AlertCircle className="text-red-500" size={24} />
              </div>
              <div>
                <h3 className="text-lg font-semibold text-slate-50">Confirm Delete</h3>
                <p className="text-slate-400 text-sm">This action cannot be undone</p>
              </div>
            </div>
            <p className="text-slate-300 mb-6">
              Are you sure you want to delete <span className="font-semibold text-slate-50">{deleteConfirm.name}</span>?
            </p>
            <div className="flex gap-3 justify-end">
              <button
                onClick={() => setDeleteConfirm(null)}
                className="px-4 py-2 bg-dark-bg border border-dark-border text-slate-300 rounded-lg hover:border-dark-hover transition-colors"
              >
                Cancel
              </button>
              <button
                onClick={() => {
                  if (deleteConfirm.type === 'user') {
                    handleDeleteUser(deleteConfirm.id);
                  } else {
                    handleDeletePost(deleteConfirm.id);
                  }
                }}
                className="px-4 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition-colors"
              >
                Delete
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default AdminDashboard;