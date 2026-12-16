-- CI 测试种子数据（每次 CI 都是全新的空库，需要预置测试依赖的账号和文章）
-- 依赖来源：
--   conftest.py 的 auth_token fixture     -> test001@example.com / 12345678
--   test_user_api.py::test_follow_user    -> test_user_002
--   test_article.py::test_get_article     -> 指定 slug 的文章（作者必须是 test_user_001）

INSERT INTO "user" (username, email, password_hash, bio, image, created_at)
VALUES
    (
        'test_user_001',
        'test001@example.com',
        '$2b$12$SlkpXLX2TyTM7EqeBaXMme34N3fIkv1vbJXWq43BK0vfivjJb6DQ.',
        '',
        'https://api.realworld.io/images/smiley-cyrus.jpeg',
        NOW()
    ),
    (
        'test_user_002',
        'test002@example.com',
        '$2b$12$6ebtryPvX.PcURGGuFNGAuBakRFBXywVBhiGT9rbzA4k8L/pedPWK',
        '',
        'https://api.realworld.io/images/smiley-cyrus.jpeg',
        NOW()
    )
ON CONFLICT (email) DO NOTHING;

INSERT INTO article (author_id, slug, title, description, body, created_at, updated_at)
SELECT
    u.id,
    'zi-dong-hua-ce-shi-xue-xi-ji-lu-0jhumsfs',
    '自动化测试学习记录',
    'Conduit接口自动化测试项目实战',
    '今天学习Python接口自动化幸存者试。',
    NOW(),
    NOW()
FROM "user" u
WHERE u.username = 'test_user_001'
ON CONFLICT (slug) DO NOTHING;
