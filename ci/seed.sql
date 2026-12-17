-- CI 测试种子数据（每次 CI 都是全新的空库，需要预置测试依赖的账号）
-- 依赖来源：
--   conftest.py 的 auth_token fixture     -> test001@example.com / 12345678
--   test_user_api.py::test_follow_user    -> test_user_002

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
