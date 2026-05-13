# 🚀 Bloome E-commerce - Railway Deployment Guide

> **Deploy Backend & Frontend مجاناً على Railway في دقائق!**

## ✅ المتطلبات قبل البدء

1. **GitHub Account** (مجاني) - https://github.com
2. **Railway Account** (مجاني) - https://railway.app
3. **Git مثبت** على الجهاز

---

## 📋 الخطوات

### **الخطوة 1️⃣: إعداد GitHub Repository**

```bash
# 1. اذهب إلى C:\Users\Lenovo\Desktop\bloome-ecommerce
cd C:\Users\Lenovo\Desktop\bloome-ecommerce

# 2. ابدأ Git repository
git init
git add .
git commit -m "Initial Bloome E-commerce deployment"

# 3. اذهب إلى GitHub وأنشئ repo جديد (https://github.com/new)
#    ثم اتبع التعليمات:
git remote add origin https://github.com/YOUR_USERNAME/bloome-ecommerce.git
git branch -M main
git push -u origin main
```

### **الخطوة 2️⃣: تسجيل على Railway**

1. اذهب إلى https://railway.app
2. اضغط "Sign Up" → اختر GitHub
3. اعطها صلاحيات الوصول إلى GitHub repos
4. ستُعاد لـ Railway dashboard

### **الخطوة 3️⃣: Deploy Backend**

1. في Railway dashboard، اضغط **"+ New Project"**
2. اختر **"Deploy from GitHub"**
3. اختر repo `bloome-ecommerce`
4. Railway سيكتشف تلقائياً أنها Python + FastAPI
5. اضغط **Deploy** ✅

### **الخطوة 4️⃣: إضافة Environment Variables**

بعد الـ deployment يبدأ، اذهب إلى **Variables** tab:

```
FRONTEND_URL = https://bloome-frontend-[YOUR-NAME].vercel.app
API_BASE_URL = https://bloome-[RAILWAY-ID].up.railway.app/api
STRIPE_SECRET_KEY = sk_test_... (اختياري حالياً)
STRIPE_PUBLISHABLE_KEY = pk_test_... (اختياري)
SECRET_KEY = your-super-secret-key-12345
DATABASE_URL = sqlite:///./bloome.db
```

### **الخطوة 5️⃣: اختبر Backend**

بعد الـ deployment ينتهي:

```
GET https://bloome-[RAILWAY-ID].up.railway.app/api/health
✅ Response: {"status":"ok","service":"Bloome E-commerce"}

GET https://bloome-[RAILWAY-ID].up.railway.app/api/products
✅ Response: [list of products]
```

### **الخطوة 6️⃣: Deploy Frontend على Vercel (مجاني)**

1. اذهب إلى https://vercel.com
2. اضغط "Sign Up" → اختر GitHub
3. اضغط "Import Project" → اختر `bloome-ecommerce`
4. في **Environment Variables** أضف:
   ```
   VITE_API_BASE_URL=https://bloome-[RAILWAY-ID].up.railway.app/api
   ```
5. اضغط **Deploy** ✅

### **الخطوة 7️⃣: تحديث Frontend Config**

في `static/js/config.js` تأكد من:

```javascript
const BLOOME_CONFIG = {
    API_BASE_URL: "https://bloome-[RAILWAY-ID].up.railway.app/api"
};
```

---

## 🎯 النتيجة النهائية

- **Backend**: `https://bloome-[ID].up.railway.app`
- **Frontend**: `https://bloome-frontend-[NAME].vercel.app`
- **Both**: متصلة ببعض ✅

---

## 💰 التكلفة

| الخدمة | المجاني | السعر |
|--------|--------|-------|
| Railway Backend | 500 ساعة/شهر | مجاني |
| Vercel Frontend | Unlimited | مجاني |
| GitHub | عدد repos unlimited | مجاني |

---

## 🔗 الروابط المهمة

- Railway Dashboard: https://railway.app/dashboard
- Vercel Dashboard: https://vercel.com/dashboard
- GitHub Repo: https://github.com/YOUR_USERNAME/bloome-ecommerce
- Stripe Dashboard: https://dashboard.stripe.com (لـ payment keys)

---

## ⚠️ ملاحظات

1. **Database**: حالياً SQLite - في الـ production يفضل PostgreSQL (Railway يوفره مجاني!)
2. **Stripe**: اختياري - الموقع يشتغل بدونها (بس بدون checkout)
3. **CORS**: تأكد أن الـ frontend URL مسجلة في backend CORS config

---

## 🆘 Troubleshooting

### ❌ Build Failed
```
تأكد من requirements.txt صحيح:
- فيه python-3.11.7+ installed
- كل الـ dependencies موثقة
```

### ❌ 502 Bad Gateway
```
- تأكد من Procfile صحيح (uvicorn command)
- تأكد من PORT متغير بيتقرأ من environment
```

### ❌ Frontend Can't Connect to Backend
```
- تأكد من CORS enabled في main.py
- تأكد من API_BASE_URL محدثة في frontend
- تأكد من HTTPS (مش HTTP)
```

---

**Ready? Let's go! 🚀**
