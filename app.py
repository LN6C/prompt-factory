from flask import Flask, render_template, request

app = Flask(__name__)

# ========== 首页 ==========
@app.route('/')
def home():
    return render_template('index.html')

# ========== 场景1：请假条 ==========
@app.route('/leave')
def leave():
    return render_template('leave.html')

@app.route('/generate_leave', methods=['POST'])
def generate_leave():
    reason = request.form.get('reason', '')
    days = request.form.get('days', '')
    tone = request.form.get('tone', '正式')
    number = request.form.get('number', '')
    
    prompt = f"""你是一位资深行政助理，擅长职场沟通。

请帮我写一封请假申请，要求如下：
- 请假原因：{reason}
- 请假天数：{days}天
- 语气风格：{tone}
- 字数控制在{number}字以内，措辞专业得体
- 必须包含：工作交接安排、紧急联系方式

直接输出邮件正文，不要解释。"""
    
    return render_template('leave.html', prompt=prompt, reason=reason, days=days, tone=tone, number=number)

# ========== 场景2：周报 ==========
@app.route('/weekly')
def weekly():
    return render_template('weekly.html')

@app.route('/generate_weekly', methods=['POST'])
def generate_weekly():
    job = request.form.get('job', '')
    works = request.form.get('works', '')
    data = request.form.get('data', '')
    tone = request.form.get('tone', '正式')
    
    prompt = f"""你是一位资深{job}，擅长工作总结与汇报。

请根据以下信息写一份周报，要求如下：
- 岗位：{job}
- 本周主要工作：{works}
- 关键数据/成果：{data}
- 语气风格：{tone}
- 必须包含：本周完成事项、遇到的问题、下周计划、需要协调的资源
- 使用STAR格式或OKR格式，突出量化指标
- 字数适中，条理清晰，适合直接提交给上级

直接输出周报正文，不要解释。"""
    
    return render_template('weekly.html', prompt=prompt, job=job, works=works, data=data, tone=tone)

# ========== 场景3：论文降重（新增） ==========
@app.route('/rewrite')
def rewrite():
    return render_template('rewrite.html')

@app.route('/generate_rewrite', methods=['POST'])
def generate_rewrite():
    original = request.form.get('original', '')
    subject = request.form.get('subject', '')
    degree = request.form.get('degree', '中度')
    
    prompt = f"""你是一位{subject}领域的资深学术编辑，精通论文写作与学术规范。

请对以下段落进行降重改写，要求如下：
- 学科领域：{subject}
- 降重程度：{degree}
- 保持原意和学术性不变
- 调整句式结构，避免连续13字与原文重复
- 替换同义词，使用学术化表达
- 保留所有专业术语和数据
- 输出格式：直接给出改写后的段落，不要解释改写思路

原文段落：
{original}"""
    
    return render_template('rewrite.html', prompt=prompt, original=original, subject=subject, degree=degree)

if __name__ == '__main__':
    app.run(debug=True)