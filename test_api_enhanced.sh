#!/bin/bash

# Enhanced API Test Suite - Tests routing fixes and comprehensive functionality
BASE_URL="http://localhost:8123"
API_URL="${BASE_URL}/api"

echo "🧪 Enhanced GenAI Training Hub API Test Suite"
echo "=============================================="
echo "Base URL: $BASE_URL"
echo "Testing trailing slash routing fixes and comprehensive functionality"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

PASS_COUNT=0
FAIL_COUNT=0

# Function to test endpoint with detailed output
test_endpoint() {
    local method=$1
    local endpoint=$2
    local description=$3
    local expected_status=${4:-200}
    local headers=${5:-""}
    local data=${6:-""}
    
    echo -n "  Testing $description... "
    
    local curl_cmd="curl -s -w \"\\n%{http_code}\" -X $method $headers"
    if [ -n "$data" ]; then
        curl_cmd="$curl_cmd -H \"Content-Type: application/json\" -d '$data'"
    fi
    curl_cmd="$curl_cmd \"$API_URL$endpoint\""
    
    response=$(eval $curl_cmd)
    status_code=$(echo "$response" | tail -n1)
    body=$(echo "$response" | head -n -1)
    
    if [ "$status_code" -eq "$expected_status" ]; then
        echo -e "${GREEN}✅ PASS${NC} (HTTP $status_code)"
        ((PASS_COUNT++))
        return 0
    else
        echo -e "${RED}❌ FAIL${NC} (HTTP $status_code, expected $expected_status)"
        if [ ${#body} -lt 200 ]; then
            echo "    Response: $body"
        fi
        ((FAIL_COUNT++))
        return 1
    fi
}

# Wait for server
echo "⏳ Waiting for server to be ready..."
for i in {1..10}; do
    if curl -s "$BASE_URL" > /dev/null 2>&1; then
        echo "✅ Server is ready!"
        break
    fi
    echo "   Attempt $i/10... waiting 2s"
    sleep 2
done

# Test 1: Basic Connectivity & Health
echo ""
echo -e "${BLUE}🌐 Testing Basic Connectivity${NC}"
echo "------------------------------"

echo -n "  Testing main page... "
response=$(curl -s -w "\n%{http_code}" "$BASE_URL/")
status_code=$(echo "$response" | tail -n1)
if [ "$status_code" -eq "200" ]; then
    echo -e "${GREEN}✅ PASS${NC} (HTTP $status_code)"
    ((PASS_COUNT++))
else
    echo -e "${RED}❌ FAIL${NC} (HTTP $status_code)"
    ((FAIL_COUNT++))
fi

echo -n "  Testing API docs... "
response=$(curl -s -w "\n%{http_code}" "$BASE_URL/docs")
status_code=$(echo "$response" | tail -n1)
if [ "$status_code" -eq "200" ]; then
    echo -e "${GREEN}✅ PASS${NC} (HTTP $status_code)"
    ((PASS_COUNT++))
else
    echo -e "${RED}❌ FAIL${NC} (HTTP $status_code)"
    ((FAIL_COUNT++))
fi

# Test 2: Authentication
echo ""
echo -e "${BLUE}🔐 Testing Authentication${NC}"
echo "----------------------------"

# Test admin login
echo -n "  Testing admin login... "
login_response=$(curl -s -w "\n%{http_code}" -X POST -H "Content-Type: application/json" -d '{"email":"admin@gbt.com","password":"admin123"}' "$API_URL/auth/login")
login_status=$(echo "$login_response" | tail -n1)
login_body=$(echo "$login_response" | head -n -1)

if [ "$login_status" -eq "200" ]; then
    echo -e "${GREEN}✅ PASS${NC} (HTTP $login_status)"
    admin_token=$(echo "$login_body" | python3 -c "import sys, json; print(json.load(sys.stdin)['access_token'])" 2>/dev/null)
    if [ -n "$admin_token" ]; then
        ADMIN_AUTH_HEADER="-H \"Authorization: Bearer $admin_token\""
        ((PASS_COUNT++))
    else
        echo -e "${YELLOW}    ⚠️  Could not extract admin token${NC}"
        ADMIN_AUTH_HEADER=""
    fi
else
    echo -e "${RED}❌ FAIL${NC} (HTTP $login_status)"
    ADMIN_AUTH_HEADER=""
    ((FAIL_COUNT++))
fi

# Test user login with existing demo user
echo -n "  Testing demo user login... "
user_response=$(curl -s -w "\n%{http_code}" -X POST -H "Content-Type: application/json" -d '{"email":"john.developer@company.com","password":"password123"}' "$API_URL/auth/login")
user_status=$(echo "$user_response" | tail -n1)
user_body=$(echo "$user_response" | head -n -1)

if [ "$user_status" -eq "200" ]; then
    echo -e "${GREEN}✅ PASS${NC} (HTTP $user_status)"
    user_token=$(echo "$user_body" | python3 -c "import sys, json; print(json.load(sys.stdin)['access_token'])" 2>/dev/null)
    if [ -n "$user_token" ]; then
        USER_AUTH_HEADER="-H \"Authorization: Bearer $user_token\""
        ((PASS_COUNT++))
    else
        echo -e "${YELLOW}    ⚠️  Could not extract user token${NC}"
        USER_AUTH_HEADER=""
    fi
else
    echo -e "${RED}❌ FAIL${NC} (HTTP $user_status)"
    USER_AUTH_HEADER=""
    ((FAIL_COUNT++))
fi

# Test 3: Critical Routing Fix - Trailing Slash Issues
echo ""
echo -e "${BLUE}🔧 Testing Trailing Slash Routing Fixes${NC}"
echo "--------------------------------------------"

# Test courses endpoints (both with and without trailing slash)
test_endpoint "GET" "/courses" "List courses (no trailing slash)"
test_endpoint "GET" "/courses/" "List courses (with trailing slash)"

# Test requests endpoints
test_endpoint "GET" "/requests" "List requests (no trailing slash)"  
test_endpoint "GET" "/requests/" "List requests (with trailing slash)"

# Test users endpoints (admin required)
if [ -n "$admin_token" ]; then
    eval "test_endpoint \"GET\" \"/users\" \"List users (no trailing slash)\" 200 \"$ADMIN_AUTH_HEADER\""
    eval "test_endpoint \"GET\" \"/users/\" \"List users (with trailing slash)\" 200 \"$ADMIN_AUTH_HEADER\""
fi

# Test votes endpoints  
if [ -n "$user_token" ]; then
    eval "test_endpoint \"GET\" \"/votes/my-votes\" \"Get my votes\" 200 \"$USER_AUTH_HEADER\""
fi

# Test comments endpoints
eval "test_endpoint \"GET\" \"/comments\" \"List comments (no trailing slash)\" 200 \"$USER_AUTH_HEADER\""
eval "test_endpoint \"GET\" \"/comments/\" \"List comments (with trailing slash)\" 200 \"$USER_AUTH_HEADER\""

# Test 4: Courses API Functionality
echo ""
echo -e "${BLUE}📚 Testing Courses API Functionality${NC}"
echo "------------------------------------"

test_endpoint "GET" "/courses/trending" "Get trending courses"
test_endpoint "GET" "/courses/recommendations/DEVELOPER" "Get developer recommendations"
test_endpoint "GET" "/courses/recommendations/PRODUCT_MANAGER" "Get PM recommendations" 
test_endpoint "GET" "/courses/recommendations/BUSINESS_ANALYST" "Get BA recommendations"

# Test with filters
test_endpoint "GET" "/courses?persona=DEVELOPER" "Filter courses by developer persona"
test_endpoint "GET" "/courses?difficulty=Beginner" "Filter courses by beginner difficulty"
test_endpoint "GET" "/courses?platform=LinkedIn" "Filter courses by LinkedIn platform"

# Test 5: Training Requests
echo ""
echo -e "${BLUE}📝 Testing Training Requests${NC}"
echo "-------------------------------"

test_endpoint "GET" "/requests/top" "Get top training requests"

# Submit a new request if authenticated
if [ -n "$user_token" ]; then
    request_data='{"request_type":"TOPIC","title":"Advanced API Security","description":"Need training on API security best practices","business_justification":"Critical for our platform security"}'
    eval "test_endpoint \"POST\" \"/requests\" \"Submit training request\" 200 \"$USER_AUTH_HEADER\" '$request_data'"
fi

# Test 6: Voting System
echo ""
echo -e "${BLUE}🗳️ Testing Voting System${NC}"
echo "-------------------------"

test_endpoint "GET" "/votes/leaderboard" "Get voting leaderboard"

if [ -n "$user_token" ]; then
    eval "test_endpoint \"GET\" \"/votes/my-votes\" \"Get user votes\" 200 \"$USER_AUTH_HEADER\""
    
    # Try to cast a vote (may fail if already voted or no votes left)
    vote_data='{"course_id":"linkedin-learning-1","vote_weight":1}'
    eval "test_endpoint \"POST\" \"/votes\" \"Cast vote (may fail if duplicate)\" 200 \"$USER_AUTH_HEADER\" '$vote_data'" || echo "    (Vote failure expected if already voted)"
fi

# Test 7: Comments System  
echo ""
echo -e "${BLUE}💬 Testing Comments System${NC}"
echo "----------------------------"

if [ -n "$user_token" ]; then
    # Add a comment
    comment_data='{"course_id":"linkedin-learning-1","content":"Great course for learning FastAPI!","comment_type":"REVIEW"}'
    eval "test_endpoint \"POST\" \"/comments\" \"Add comment\" 200 \"$USER_AUTH_HEADER\" '$comment_data'"
fi

# Test 8: Admin Functions
echo ""
echo -e "${BLUE}👑 Testing Admin Functions${NC}"
echo "----------------------------"

if [ -n "$admin_token" ]; then
    eval "test_endpoint \"GET\" \"/admin/stats\" \"Get admin stats\" 200 \"$ADMIN_AUTH_HEADER\""
    
    # Test seeding (may fail if already seeded)
    eval "test_endpoint \"POST\" \"/admin/seed-data\" \"Seed database\" 200 \"$ADMIN_AUTH_HEADER\"" || echo "    (Seed failure expected if already seeded)"
fi

# Test unauthorized access
test_endpoint "GET" "/admin/stats" "Admin stats without auth (should fail)" 401
test_endpoint "GET" "/users" "Users list without auth (should fail)" 401

# Test 9: Error Handling & Edge Cases
echo ""
echo -e "${BLUE}⚠️ Testing Error Handling${NC}"
echo "----------------------------"

test_endpoint "GET" "/courses/nonexistent" "Non-existent course" 404
test_endpoint "GET" "/users/invalid-id" "Invalid user ID" 401
test_endpoint "POST" "/auth/login" "Invalid login" 400 "" '{"email":"invalid","password":"wrong"}'

# Test 10: Static Files & Frontend
echo ""
echo -e "${BLUE}🌍 Testing Frontend & Static Files${NC}"
echo "-----------------------------------"

echo -n "  Testing React build files... "
# Try to find any static JS files
js_files=$(curl -s "$BASE_URL/" | grep -o '/static/js/[^"]*\.js' | head -1)
if [ -n "$js_files" ]; then
    js_response=$(curl -s -w "\n%{http_code}" "$BASE_URL$js_files")
    js_status=$(echo "$js_response" | tail -n1)
    if [ "$js_status" -eq "200" ]; then
        echo -e "${GREEN}✅ PASS${NC} (HTTP $js_status)"
        ((PASS_COUNT++))
    else
        echo -e "${RED}❌ FAIL${NC} (HTTP $js_status)"
        ((FAIL_COUNT++))
    fi
else
    echo -e "${YELLOW}⚠️ SKIP${NC} (No JS files found in HTML)"
fi

# Final Summary
echo ""
echo "================================================"
echo -e "${BLUE}📊 TEST RESULTS SUMMARY${NC}"
echo "================================================"
echo -e "✅ Passed: ${GREEN}$PASS_COUNT${NC}"
echo -e "❌ Failed: ${RED}$FAIL_COUNT${NC}"
echo -e "📈 Success Rate: $(( PASS_COUNT * 100 / (PASS_COUNT + FAIL_COUNT) ))%"
echo ""

if [ $FAIL_COUNT -eq 0 ]; then
    echo -e "${GREEN}🎉 ALL TESTS PASSED! API is working robustly.${NC}"
else
    echo -e "${YELLOW}⚠️  Some tests failed. Check the output above for details.${NC}"
fi

echo ""
echo "🌐 Application URLs:"
echo "   Frontend: $BASE_URL"
echo "   API Docs: $BASE_URL/docs"
echo ""
echo "🔑 Demo Login Credentials:"
echo "   Admin: admin@gbt.com / admin123"  
echo "   Developer: john.developer@company.com / password123"
echo "   PM: david.pm@company.com / password123"
echo "   BA: anna.ba@company.com / password123"
echo ""
echo "✨ Key Features Tested:"
echo "   ✅ Trailing slash routing fixes"
echo "   ✅ Authentication & authorization"
echo "   ✅ Course browsing & filtering"
echo "   ✅ Voting system"
echo "   ✅ Training requests"
echo "   ✅ Comments system"
echo "   ✅ Admin dashboard"
echo "   ✅ Error handling"