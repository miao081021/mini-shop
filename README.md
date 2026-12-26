# mini-shop · 商品展示

**在线访问**：http://118.89.174.141:5003 （腾讯云 Ubuntu + systemd 托管；必须带端口号 :5003）

一个用 Flask + SQLAlchemy 做的微型商品展示站：从 SQLite 数据库读取商品，展示列表页和详情页。

这是「小京东」项目的第一块骨头——先把「数据库 → 后端 → 页面」这条链路走通，后续在此基础上加购物车、下单、登录。

## 功能

- 商品列表页 `/`：展示所有商品的名称、价格、图片
- 商品详情页 `/product/<id>`：展示单个商品的完整信息
- 注册 / 登录 / 退出：密码哈希存储，登录状态存 Session
- 下单：登录校验 → 库存校验 → 扣库存 + 创建订单（事务，失败回滚）
- 不存在的商品 id 自动返回 404（`get_or_404`）

## 技术栈

- Python 3.13
- Flask 3.1（Web 框架）
- Flask-SQLAlchemy 3.1（ORM）
- SQLite（嵌入式数据库，一个 `.db` 文件）

## 本地运行

```bash
# 1. 创建并激活虚拟环境
python -m venv venv
source venv/Scripts/activate      # Windows Git Bash
# venv\Scripts\activate           # Windows CMD/PowerShell

# 2. 安装依赖
pip install -r requirements.txt

# 3. 灌入示例数据（只需运行一次）
python init_data.py

# 4. 启动服务
python app.py
```

浏览器打开 <http://127.0.0.1:5003> 查看。

> 注意：`127.0.0.1` 指"这台电脑自己"，只有在本地跑起服务后才有意义——别人访问不到。要给其他人看，请用上面的在线地址。

> 注意：`instance/product.db` 有意不纳入版本控制（见 `.gitignore`）。clone 后必须先运行 `python init_data.py`，否则数据库为空，页面会显示「暂无商品」。

## 项目结构

```
mini-shop/
├── app.py              # 应用入口：建模 + 路由
├── init_data.py        # 种子数据脚本（运行一次）
├── requirements.txt    # 依赖清单
├── .gitignore          # 排除 venv / 数据库 / 缓存
└── templates/
    ├── index.html      # 商品列表（{% for %} 循环渲染）
    └── detail.html     # 商品详情
```

## 核心知识点

- **ORM 建模**：`class Product(db.Model)` 定义表结构，`db.Column` 声明列，`primary_key=True` 自动编号
- **查询**：`Product.query.all()` 查全部，`Product.query.get_or_404(id)` 查单个并自动处理 404
- **模板渲染**：`render_template` 把数据交给 HTML；`{{ }}` 填值、`{% for %}` 循环
- **动态路由**：`/product/<id>` 让一个路由服务任意商品
- **分层**：`init_data.py` 负责存数据，`app.py` 负责查数据，`templates/` 负责显示数据——三者互不混

## 已知限制 / 下一步

- 价格用 `Float` 存储，真实电商应改用 `Decimal` 或整数分（避免浮点精度误差）
- 图片使用占位图服务 `via.placeholder.com`，可能加载不稳定
- 尚未实现：登录注册、购物车、下单事务、支付模拟——规划中的 v2 功能
