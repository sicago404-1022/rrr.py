<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>나의 추억 아카이브</title>
    <style>
        body { font-family: 'Pretendard', sans-serif; background-color: #f9f9f9; padding: 20px; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 15px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); }
        h1 { text-align: center; color: #333; }
        
        /* 입력 폼 */
        .upload-section { display: flex; flex-direction: column; gap: 10px; margin-bottom: 30px; padding: 20px; border: 1px dashed #ccc; border-radius: 10px; }
        input, textarea, select { padding: 10px; border: 1px solid #ddd; border-radius: 5px; }
        button { padding: 10px; background-color: #4A90E2; color: white; border: none; border-radius: 5px; cursor: pointer; }
        button:hover { background-color: #357ABD; }

        /* 월별 필터 */
        .filter-section { margin-bottom: 20px; text-align: center; }
        
        /* 아카이브 리스트 */
        .memory-list { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 20px; }
        .memory-card { border: 1px solid #eee; padding: 10px; border-radius: 10px; background: #fff; }
        .memory-card img { width: 100%; height: 150px; object-fit: cover; border-radius: 5px; }
        .memory-card h3 { font-size: 16px; margin: 10px 0 5px; }
        .memory-card p { font-size: 14px; color: #666; margin: 0; }
        .month-tag { display: inline-block; background: #eee; padding: 2px 8px; border-radius: 10px; font-size: 12px; margin-bottom: 5px; }
    </style>
</head>
<body>

<div class="container">
    <h1>Moments Archive</h1>

    <div class="upload-section">
        <select id="monthSelect">
            <option value="1">1월</option><option value="2">2월</option><option value="3">3월</option>
            <option value="4">4월</option><option value="5">5월</option><option value="6">6월</option>
            <option value="7">7월</option><option value="8">8월</option><option value="9">9월</option>
            <option value="10">10월</option><option value="11">11월</option><option value="12">12월</option>
        </select>
        <input type="file" id="imageInput" accept="image/*">
        <input type="text" id="titleInput" placeholder="제목을 입력하세요">
        <textarea id="descInput" placeholder="추억의 내용을 적어주세요"></textarea>
        <button onclick="saveMemory()">저장하기</button>
    </div>

    <hr>

    <div class="filter-section">
        <label>월별 보기: </label>
        <select id="filterMonth" onchange="renderMemories()">
            <option value="all">전체보기</option>
            <option value="1">1월</option><option value="2">2월</option><option value="3">3월</option>
            <option value="4">4월</option><option value="5">5월</option><option value="6">6월</option>
            <option value="7">7월</option><option value="8">8월</option><option value="9">9월</option>
            <option value="10">10월</option><option value="11">11월</option><option value="12">12월</option>
        </select>
    </div>

    <div class="memory-list" id="memoryList"></div>
</div>

<script>
    let memories = JSON.parse(localStorage.getItem('myMemories')) || [];

    function saveMemory() {
        const month = document.getElementById('monthSelect').value;
        const title = document.getElementById('titleInput').value;
        const desc = document.getElementById('descInput').value;
        const file = document.getElementById('imageInput').files[0];

        if (!file || !title) return alert("사진과 제목을 입력해주세요!");

        const reader = new FileReader();
        reader.onload = function(e) {
            const newMemory = {
                id: Date.now(),
                month: month,
                title: title,
                desc: desc,
                image: e.target.result // Base64로 저장
            };
            memories.push(newMemory);
            localStorage.setItem('myMemories', JSON.stringify(memories));
            renderMemories();
            clearInputs();
        };
        reader.readAsDataURL(file);
    }

    function renderMemories() {
        const filter = document.getElementById('filterMonth').value;
        const list = document.getElementById('memoryList');
        list.innerHTML = '';

        const filtered = filter === 'all' ? memories : memories.filter(m => m.month === filter);

        filtered.forEach(m => {
            list.innerHTML += `
                <div class="memory-card">
                    <span class="month-tag">${m.month}월</span>
                    <img src="${m.image}" alt="추억사진">
                    <h3>${m.title}</h3>
                    <p>${m.desc}</p>
                </div>
            `;
        });
    }

    function clearInputs() {
        document.getElementById('titleInput').value = '';
        document.getElementById('descInput').value = '';
        document.getElementById('imageInput').value = '';
    }

    // 초기 로드 시 렌더링
    renderMemories();
</script>

</body>
</html>
