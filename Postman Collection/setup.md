# NeoSapients Postman Setup Guide

This guide provides comprehensive setup instructions for using Postman with the NeoSapients API.

## 🚀 Initial Setup

### Prerequisites
- **Postman Desktop App** installed (version 10.0 or higher recommended)
- **NeoSapients API Server** running locally (`make start`)
- **Database** properly seeded with initial data (`make db-reset`)

### Step 1: Download Collections
1. Navigate to the `Postman Collection/` directory in your project
2. Download these files:
   - `NeoSapients_Platform_Core.postman_collection.json`
   - `NeoSapients_Tenant_AcmeCorp.postman_collection.json`
   - `NeoSapients_API_Environment.postman_environment.json`

### Step 2: Import into Postman
1. Open Postman Desktop App
2. Click **Import** button (top left)
3. Import each collection file:
   - **Platform Core Collection**: Contains platform-level APIs
   - **Tenant AcmeCorp Collection**: Contains tenant-specific APIs
   - **API Environment**: Contains environment variables

### Step 3: Configure Environment
1. In Postman, select **"NeoSapients Local Environment"** from the environment dropdown (top right)
2. Verify these variables are set:
   - `BASE_URL`: `http://localhost:8000`
   - `PLATFORM_ADMIN_EMAIL`: `admin@neosapients.ai`
   - `PLATFORM_ADMIN_PASSWORD`: `neosapients@12`

### Step 4: Test API Connection
1. Run the **Health Check** request:
   - Method: `GET`
   - URL: `{{BASE_URL}}/health`
2. Verify response shows `{"status": "healthy"}`

## 🔐 Platform Token Authentication Setup

### Step 1: Login to Get Platform Token
1. Open the "🔐 Authentication" folder in Platform Core Collection
2. Run "1. Platform Admin Login" request
3. Check the console for token setup confirmation

### Step 2: Verify Token Setup
1. Run any authenticated request (e.g., "Get All Employees")
2. Check that the request succeeds with 200 status
3. Verify the Authorization header is set correctly

## 🔧 Manual Token Setup

If automatic token setup isn't working, follow these steps:

### Option 1: Using the Setup Script
1. Copy the setup script below into the "Tests" tab of your login request
2. Run the login request
3. Check the console for setup confirmation

**Setup Script for Login Requests:**
```javascript
// Clear any existing tokens first
pm.environment.unset('PLATFORM_TOKEN');
pm.environment.unset('TOKEN');
pm.environment.unset('AUTH_TOKEN');

// Check if login was successful
if (pm.response.code === 200) {
    try {
        const response = pm.response.json();
        
        // Validate response structure
        if (!response.access_token) {
            console.error('❌ No access_token found in response');
            pm.test('Response contains access_token', () => {
                pm.expect(response).to.have.property('access_token');
            });
            return;
        }
        
        // Set the platform token
        pm.environment.set('PLATFORM_TOKEN', response.access_token);
        pm.environment.set('TOKEN', response.access_token);
        pm.environment.set('AUTH_TOKEN', response.access_token);
        
        // Log success
        console.log('✅ Platform Token Set Successfully');
        console.log('🔑 Token:', response.access_token.substring(0, 20) + '...');
        console.log('👤 User:', response.user?.username || 'Unknown');
        console.log('🎭 Roles:', response.user?.roles?.join(', ') || 'None');
        console.log('🌐 Scope:', response.user?.scope || 'Unknown');
        
        // Verify token is set
        const token = pm.environment.get('PLATFORM_TOKEN');
        if (token) {
            console.log('✅ Environment variable PLATFORM_TOKEN is set');
        } else {
            console.error('❌ Failed to set PLATFORM_TOKEN environment variable');
        }
        
        // Test token format (should be a valid JWT)
        const tokenParts = response.access_token.split('.');
        if (tokenParts.length === 3) {
            console.log('✅ Token appears to be valid JWT format');
        } else {
            console.warn('⚠️ Token does not appear to be in JWT format');
        }
        
    } catch (error) {
        console.error('❌ Error parsing response:', error.message);
        pm.test('Response is valid JSON', () => {
            pm.expect(pm.response.json()).to.not.be.null;
        });
    }
} else {
    console.error('❌ Login failed with status:', pm.response.code);
    console.error('Response:', pm.response.text());
    
    // Test for specific error cases
    pm.test('Login should succeed', () => {
        pm.expect(pm.response.code).to.equal(200);
    });
}
```

### Option 2: Manual Environment Variable Setup
1. After successful login, copy the `access_token` from the response
2. In Postman, go to Environment variables
3. Set `PLATFORM_TOKEN` to the copied token value
4. Set `TOKEN` to the same value (for compatibility)

## 🧪 Testing Token Setup

### Using the Test Script
1. Copy the test script below into the "Tests" tab of any authenticated request
2. Run the request
3. Check the test results and console output

**Test Script for Authenticated Requests:**
```javascript
// Test 1: Check if token exists
pm.test("PLATFORM_TOKEN environment variable exists", function () {
    const token = pm.environment.get('PLATFORM_TOKEN');
    pm.expect(token).to.not.be.undefined;
    pm.expect(token).to.not.be.null;
    pm.expect(token).to.not.be.empty;
});

// Test 2: Check if token is valid JWT format
pm.test("Token is valid JWT format", function () {
    const token = pm.environment.get('PLATFORM_TOKEN');
    const parts = token.split('.');
    pm.expect(parts).to.have.lengthOf(3);
});

// Test 3: Check if Authorization header is set
pm.test("Authorization header is set correctly", function () {
    const authHeader = pm.request.headers.get('Authorization');
    pm.expect(authHeader).to.not.be.undefined;
    pm.expect(authHeader).to.include('Bearer ');
    
    const token = pm.environment.get('PLATFORM_TOKEN');
    pm.expect(authHeader).to.include(token);
});

// Test 4: Check if request succeeds with token
pm.test("Request succeeds with authentication", function () {
    pm.expect(pm.response.code).to.be.oneOf([200, 201, 204]);
});

// Test 5: Check if response is valid JSON (for most endpoints)
if (pm.response.headers.get('Content-Type') && pm.response.headers.get('Content-Type').includes('application/json')) {
    pm.test("Response is valid JSON", function () {
        pm.response.to.have.jsonBody();
    });
}

// Log token information for debugging
const token = pm.environment.get('PLATFORM_TOKEN');
if (token) {
    console.log('🔍 Token Debug Information:');
    console.log('   Length:', token.length);
    console.log('   Prefix:', token.substring(0, 20) + '...');
    
    // Try to decode JWT payload
    try {
        const parts = token.split('.');
        if (parts.length === 3) {
            const payload = JSON.parse(atob(parts[1]));
            console.log('   Expires:', new Date(payload.exp * 1000));
            console.log('   Issued:', new Date(payload.iat * 1000));
            console.log('   Subject:', payload.sub);
            console.log('   Username:', payload.username);
            console.log('   Roles:', payload.roles);
            console.log('   Scope:', payload.scope);
            
            // Check if token is expired
            const now = Math.floor(Date.now() / 1000);
            if (payload.exp && payload.exp < now) {
                console.warn('⚠️ Token appears to be expired!');
                pm.test("Token is not expired", function () {
                    pm.expect(payload.exp).to.be.greaterThan(now);
                });
            } else {
                console.log('✅ Token is valid and not expired');
            }
        }
    } catch (e) {
        console.log('   Could not decode payload:', e.message);
    }
} else {
    console.error('❌ No PLATFORM_TOKEN found in environment');
}

// Check for common authentication errors
pm.test("No authentication errors", function () {
    if (pm.response.code === 401) {
        pm.expect(pm.response.json()).to.not.have.property('detail', 'Invalid token');
        pm.expect(pm.response.json()).to.not.have.property('detail', 'Token expired');
    }
});

pm.test("No authorization errors", function () {
    if (pm.response.code === 403) {
        console.warn('⚠️ Authorization error - user may not have required permissions');
    }
});

if (pm.response.code === 200 || pm.response.code === 201) {
    console.log('✅ Request successful with authentication');
    
    // For list endpoints, check if we get expected data structure
    try {
        const response = pm.response.json();
        if (response.items !== undefined) {
            console.log('📋 List response detected');
            console.log('   Total items:', response.total || 'unknown');
            console.log('   Items returned:', response.items.length);
        }
    } catch (e) {
        // Not a JSON response or different structure
    }
}
```

### Manual Verification
```javascript
// Add this to any request's Tests tab
const token = pm.environment.get('PLATFORM_TOKEN');
console.log('Token exists:', !!token);
console.log('Token length:', token ? token.length : 0);
console.log('Token format:', token ? token.split('.').length === 3 : false);
```

## 🔍 Troubleshooting

### Common Issues

#### Issue 1: "User not found" error
**Cause**: Invalid credentials or user doesn't exist
**Solution**: 
- Verify credentials in environment variables
- Check that the user exists in the database
- Use correct email format: `admin@neosapients.ai`

#### Issue 2: Token not being set
**Cause**: Login response parsing issue
**Solution**:
- Check that login returns 200 status
- Verify response contains `access_token`
- Use the setup script to handle edge cases

#### Issue 3: "Invalid token" error
**Cause**: Token expired or malformed
**Solution**:
- Re-login to get a fresh token
- Check token format (should be JWT with 3 parts)
- Verify token hasn't expired

#### Issue 4: Authorization header not set
**Cause**: Environment variable not configured
**Solution**:
- Set `PLATFORM_TOKEN` environment variable
- Use Pre-request Script to set Authorization header
- Check that the variable name matches exactly

### Debug Commands

Add these to any request's Tests tab for debugging:

```javascript
// Debug environment variables
console.log('All environment variables:', pm.environment.toObject());

// Debug request headers
console.log('Request headers:', pm.request.headers.toObject());

// Debug response
console.log('Response status:', pm.response.code);
console.log('Response headers:', pm.response.headers.toObject());
```

## 📋 Pre-request Script for Automatic Headers

Add this to any request that needs authentication:

```javascript
// Automatic Authorization header setup
const token = pm.environment.get('PLATFORM_TOKEN');
if (token) {
    pm.request.headers.add({
        key: 'Authorization',
        value: `Bearer ${token}`
    });
    console.log('✅ Authorization header set automatically');
} else {
    console.warn('⚠️ No PLATFORM_TOKEN found. Please login first.');
}
```

## 🔄 Token Refresh

When tokens expire (default: 30 minutes), you'll need to refresh:

1. Run the login request again
2. The setup script will automatically update the token
3. Continue with your API testing

## 📝 Environment Variables Reference

| Variable | Purpose | Example |
|----------|---------|---------|
| `PLATFORM_TOKEN` | Primary authentication token | JWT token string |
| `TOKEN` | Alternative token variable | Same as PLATFORM_TOKEN |
| `AUTH_TOKEN` | Legacy token variable | Same as PLATFORM_TOKEN |
| `BASE_URL` | API base URL | `http://localhost:8000` |
| `PLATFORM_ADMIN_EMAIL` | Admin login email | `admin@neosapients.ai` |
| `PLATFORM_ADMIN_PASSWORD` | Admin login password | `neosapients@12` |

## ✅ Success Indicators

When token setup is working correctly, you should see:

1. ✅ Login request returns 200 status
2. ✅ Console shows "Platform Token Set Successfully"
3. ✅ `PLATFORM_TOKEN` environment variable is set
4. ✅ Authenticated requests return 200/201 status
5. ✅ Authorization header is present in requests
6. ✅ No "Invalid token" or "Unauthorized" errors

## 🆘 Getting Help

If you're still having issues:

1. Check the console output for error messages
2. Verify your environment variables are set correctly
3. Ensure the API server is running (`make start`)
4. Check that the database is properly seeded
5. Review the backend logs for authentication errors

## 📚 Related Files

- `NeoSapients_Platform_Core.postman_collection.json` - API collection
- `NeoSapients_API_Environment.postman_environment.json` - Environment variables
