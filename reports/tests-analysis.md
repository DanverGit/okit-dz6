# Дополнительный анализ тестов

## vulture src tests vulture_whitelist.py

Код возврата 3.

```text
tests\ru\hse\client\TestServerClientSystem.py:25: unused method 'server_for_tests' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:112: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:95: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:231: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:292: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:538: unused attribute 'side_effect' (60% confidence)

```

## bandit -r tests

Код возврата 1.

```text
Run started:2026-12-10 13:38:07.811759+00:00

Test results:
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: tests\ru\hse\client\TestServerClientSystem.py:5:0
4	import pytest
5	from subprocess import Popen, PIPE, STDOUT, TimeoutExpired
6	from shutil import which

--------------------------------------------------
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:41:22
40	        with log.open("w", encoding="utf-8") as output:
41	            process = Popen(
42	                [java, "-jar", jar_path.name],
43	                cwd=str(server_dir),
44	                stdin=PIPE,
45	                stdout=output,
46	                stderr=STDOUT,
47	                text=True,
48	            )
49	            try:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:73:8
72	
73	        assert account is not None
74	        assert account.active_session is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:74:8
73	        assert account is not None
74	        assert account.active_session is not None
75	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:87:8
86	
87	        assert account is not None
88	        assert account.active_session is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:88:8
87	        assert account is not None
88	        assert account.active_session is not None
89	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:20:27
19	        correct_login = "user"
20	        correct_password = "somePassword"
21	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:31:8
30	
31	        assert account is not None, "Account is null after succeed login"
32	        assert account.active_session == correct_session, "Account session is incorrect"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:32:8
31	        assert account is not None, "Account is null after succeed login"
32	        assert account.active_session == correct_session, "Account session is incorrect"
33	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:33:8
32	        assert account.active_session == correct_session, "Account session is incorrect"
33	        assert (
34	            len(account_manager.get_exceptions()) == 0
35	        ), "Exceptions should be empty after successful login"
36	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:40:29
39	        correct_login = "user"
40	        incorrect_password = "wrongPassword"
41	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:56:8
55	
56	        assert (
57	            account is None
58	        ), "Account is not null after login with invalid credentials"
59	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:59:8
58	        ), "Account is not null after login with invalid credentials"
59	        assert (
60	            len(exceptions) == 1
61	        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
62	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:65:12
64	            response = exc.response
65	            assert (
66	                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
67	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
68	            assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:68:12
67	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
68	            assert (
69	                response.body is None
70	            ), "Response body is not null after incorrect credentials call of login"
71	        else:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:79:29
78	        correct_login = "user"
79	        incorrect_password = "somePassword"
80	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:92:8
91	
92	        assert (
93	            account is None
94	        ), "Account не должен быть создан при уже существующей авторизации"
95	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:95:8
94	        ), "Account не должен быть создан при уже существующей авторизации"
95	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
96	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:96:8
95	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
96	        assert isinstance(
97	            exc, OperationException
98	        ), "Исключение должно быть типа OperationException"
99	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:99:8
98	        ), "Исключение должно быть типа OperationException"
99	        assert (
100	            exc.response.body == correct_session
101	        ), f"Session_id в ответе отличается от {correct_session}"
102	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:102:8
101	        ), f"Session_id в ответе отличается от {correct_session}"
102	        assert (
103	            exc.response.code == OperationResponse.ALREADY_LOGGED
104	        ), "Неверный код ошибки ALREADY_LOGGED"
105	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:109:29
108	        correct_login = "user"
109	        incorrect_password = "somePassword"
110	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:124:8
123	
124	        assert (
125	            account is None
126	        ), "Account is not null after already logged state from local cache for login"
127	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:127:8
126	        ), "Account is not null after already logged state from local cache for login"
127	        assert (
128	            len(exceptions) == 1
129	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
130	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:130:8
129	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
130	        assert isinstance(
131	            exc, OperationException
132	        ), "Response is null after already logged state from local cache for login"
133	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:133:8
132	        ), "Response is null after already logged state from local cache for login"
133	        assert (
134	            exc.response.body == correct_session
135	        ), "Response body is equal to already logged session after already logged state from local cache for login"
136	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:136:8
135	        ), "Response body is equal to already logged session after already logged state from local cache for login"
136	        assert (
137	            exc.response.code == OperationResponse.ALREADY_LOGGED
138	        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
139	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:143:27
142	        correct_login = "user"
143	        correct_password = "somePassword"
144	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:158:8
157	
158	        assert (
159	            logout_result is True
160	        ), "False returned after succeed call of logout on correct state and credentials"
161	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:161:8
160	        ), "False returned after succeed call of logout on correct state and credentials"
161	        assert (
162	            len(account_manager.get_exceptions()) == 0
163	        ), "Exceptions happens during succeed call of logout on correct state and credentials"
164	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:168:27
167	        correct_login = "user"
168	        correct_password = "somePassword"
169	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:184:8
183	
184	        assert (
185	            logout_result is False
186	        ), "Logout result is true for not_logged code from remote server during logout"
187	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:187:8
186	        ), "Logout result is true for not_logged code from remote server during logout"
187	        assert (
188	            len(account_manager.get_exceptions()) == 1
189	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
190	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:190:8
189	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
190	        assert (
191	            exc.response is not None
192	        ), "Response is null for not_logged code from remote server during logout"
193	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:193:8
192	        ), "Response is null for not_logged code from remote server during logout"
193	        assert (
194	            exc.response.body is None
195	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
196	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:196:8
195	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
196	        assert (
197	            exc.response.code == OperationResponse.NOT_LOGGED
198	        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
199	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:203:27
202	        correct_login = "user"
203	        correct_password = "somePassword"
204	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:220:8
219	
220	        assert (
221	            logout_result is False
222	        ), "Logout result is true for logout call with no account in cache"
223	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:223:8
222	        ), "Logout result is true for logout call with no account in cache"
223	        assert (
224	            len(account_manager.get_exceptions()) == 1
225	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
226	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:226:8
225	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
226	        assert (
227	            exc.response is not None
228	        ), "Response is null for logout call with no account in cache"
229	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:229:8
228	        ), "Response is null for logout call with no account in cache"
229	        assert (
230	            exc.response.body is None
231	        ), "Response body is not null for logout call with no account in cache"
232	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:232:8
231	        ), "Response body is not null for logout call with no account in cache"
232	        assert (
233	            exc.response.code == OperationResponse.NOT_LOGGED
234	        ), "Response code is not NOT LOGGED for logout call with no account in cache"
235	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:245:8
244	        exc = excinfo.value
245	        assert (
246	            exc is not None
247	        ), "Exception is null after account manager init with first null argument"
248	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:248:8
247	        ), "Exception is null after account manager init with first null argument"
248	        assert (
249	            exc.response is not None
250	        ), "Exception response is null after account manager init with first null argument"
251	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:251:8
250	        ), "Exception response is null after account manager init with first null argument"
251	        assert (
252	            exc.response.code == OperationResponse.NULL_ARGUMENT
253	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
254	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:254:8
253	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
254	        assert (
255	            exc.response.body is None
256	        ), "Exception response body is not null after account manager init with first null argument"
257	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:264:8
263	        exc = excinfo.value
264	        assert (
265	            exc is not None
266	        ), "Exception is null after account manager init with second null argument"
267	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:267:8
266	        ), "Exception is null after account manager init with second null argument"
267	        assert (
268	            exc.response is not None
269	        ), "Exception response is null after account manager init with second null argument"
270	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:270:8
269	        ), "Exception response is null after account manager init with second null argument"
270	        assert (
271	            exc.response.code == OperationResponse.NULL_ARGUMENT
272	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
273	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:273:8
272	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
273	        assert (
274	            exc.response.body is None
275	        ), "Exception response body is not null after account manager init with second null argument"
276	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:283:8
282	        exc = excinfo.value
283	        assert (
284	            exc is not None
285	        ), "Exception is null after account manager init with both null arguments"
286	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:286:8
285	        ), "Exception is null after account manager init with both null arguments"
286	        assert (
287	            exc.response is not None
288	        ), "Exception response is null after account manager init with both null arguments"
289	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:289:8
288	        ), "Exception response is null after account manager init with both null arguments"
289	        assert (
290	            exc.response.code == OperationResponse.NULL_ARGUMENT
291	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
292	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:292:8
291	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
292	        assert (
293	            exc.response.body is None
294	        ), "Exception response body is not null after account manager init with both null arguments"
295	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:304:8
303	
304	        assert (
305	            account is None
306	        ), "Account is not null after login call with first null argument"
307	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:307:8
306	        ), "Account is not null after login call with first null argument"
307	        assert (
308	            len(exceptions) == 1
309	        ), "There are 0 or >1 exceptions after login call with first null argument"
310	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:310:8
309	        ), "There are 0 or >1 exceptions after login call with first null argument"
310	        assert (
311	            exc.response is not None
312	        ), "Exception response is null after login call with first null argument"
313	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:313:8
312	        ), "Exception response is null after login call with first null argument"
313	        assert (
314	            exc.response.code == OperationResponse.NULL_ARGUMENT
315	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
316	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:316:8
315	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
316	        assert (
317	            exc.response.body is None
318	        ), "Exception response body is not null after login call with first null argument"
319	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:328:8
327	
328	        assert (
329	            account is None
330	        ), "Account is not null after login call with second null argument"
331	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:331:8
330	        ), "Account is not null after login call with second null argument"
331	        assert (
332	            len(exceptions) == 1
333	        ), "There are 0 or >1 exceptions after login call with second null argument"
334	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:334:8
333	        ), "There are 0 or >1 exceptions after login call with second null argument"
334	        assert (
335	            exc.response is not None
336	        ), "Exception response is null after login call with second null argument"
337	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:337:8
336	        ), "Exception response is null after login call with second null argument"
337	        assert (
338	            exc.response.code == OperationResponse.NULL_ARGUMENT
339	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
340	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:340:8
339	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
340	        assert (
341	            exc.response.body is None
342	        ), "Exception response body is not null after login call with second null argument"
343	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:352:8
351	
352	        assert (
353	            not logout_result
354	        ), "Logout result is true after logout call with null argument"
355	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:355:8
354	        ), "Logout result is true after logout call with null argument"
355	        assert (
356	            len(exceptions) == 1
357	        ), "There are 0 or >1 exceptions after logout call with null argument"
358	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:358:8
357	        ), "There are 0 or >1 exceptions after logout call with null argument"
358	        assert (
359	            exc.response is not None
360	        ), "Exception response is null after logout call with null argument"
361	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:361:8
360	        ), "Exception response is null after logout call with null argument"
361	        assert (
362	            exc.response.code == OperationResponse.NULL_ARGUMENT
363	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
364	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:364:8
363	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
364	        assert (
365	            exc.response.body is None
366	        ), "Exception response body is not null after logout call with null argument"
367	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:371:27
370	        correct_login = "user"
371	        correct_password = "somePassword"
372	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:391:8
390	
391	        assert (
392	            not logout_result
393	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
394	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:394:8
393	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
394	        assert (
395	            len(exceptions) == 1
396	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
397	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:397:8
396	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
397	        assert (
398	            exc.response is not None
399	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
400	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:400:8
399	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
400	        assert (
401	            exc.response.code == OperationResponse.INCORRECT_SESSION
402	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
403	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:403:8
402	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
403	        assert (
404	            exc.response.body is None
405	        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:25:8
24	
25	        assert (
26	            response is not None
27	        ), "Deposit function return is null for connection error"
28	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:28:8
27	        ), "Deposit function return is null for connection error"
28	        assert (
29	            response.code == OperationResponse.CONNECTION_ERROR
30	        ), "Error code incorrect during deposit"
31	        assert response.body is None, "Body should be null for connection error"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:31:8
30	        ), "Error code incorrect during deposit"
31	        assert response.body is None, "Body should be null for connection error"
32	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:49:8
48	
49	        assert response is not None, "Response is null for correct deposit"
50	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:50:8
49	        assert response is not None, "Response is null for correct deposit"
50	        assert (
51	            response.code == OperationResponse.SUCCEED
52	        ), "Response code is not succeed for correct deposit"
53	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:53:8
52	        ), "Response code is not succeed for correct deposit"
53	        assert (
54	            response.body is not None
55	        ), "Response data field is null for correct deposit"
56	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:56:8
55	        ), "Response data field is null for correct deposit"
56	        assert isinstance(
57	            response.body, float
58	        ), "Response data field value has incorrect type for correct deposit"
59	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:59:8
58	        ), "Response data field value has incorrect type for correct deposit"
59	        assert math.isclose(
60	            response.body, delta_correct, rel_tol=1e-3
61	        ), "Returned balance after correct deposit is not equal to value added by deposit"
62	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:86:8
85	        code_message = OperationResponse.code_to_error_message(exception_code)
86	        assert (
87	            response is not None
88	        ), f"Response is null on deposit with system code({code_message})"
89	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:89:8
88	        ), f"Response is null on deposit with system code({code_message})"
89	        assert (
90	            response.code == exception_code
91	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
92	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:92:8
91	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
92	        assert (
93	            response.body is None
94	        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
95	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:106:8
105	
106	        assert (
107	            response is not None
108	        ), "Response is not null for withdraw on not connected account"
109	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:109:8
108	        ), "Response is not null for withdraw on not connected account"
109	        assert (
110	            response.code == OperationResponse.CONNECTION_ERROR
111	        ), "Response code is not connection error for not connected account and withdraw call"
112	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:112:8
111	        ), "Response code is not connection error for not connected account and withdraw call"
112	        assert (
113	            response.body is None
114	        ), "Response code is not null for withdraw on not connected account"
115	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:133:8
132	
133	        assert response is not None, "Response is null for too-much call on withdraw"
134	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:134:8
133	        assert response is not None, "Response is null for too-much call on withdraw"
134	        assert (
135	            response.code == OperationResponse.NO_MONEY
136	        ), "Response code is not NO_MONEY for too-much withdraw call"
137	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:137:8
136	        ), "Response code is not NO_MONEY for too-much withdraw call"
137	        assert math.isclose(
138	            response.body, init_balance, rel_tol=1e-3
139	        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
140	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:165:8
164	
165	        assert response is not None, "Response is null for correct withdraw"
166	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:166:8
165	        assert response is not None, "Response is null for correct withdraw"
166	        assert (
167	            response.code == OperationResponse.SUCCEED
168	        ), "Response code is not Succeed for correct withdraw"
169	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:169:8
168	        ), "Response code is not Succeed for correct withdraw"
169	        assert (
170	            response.body is not None
171	        ), "Response data is null when it needs to be not-null for correct withdraw"
172	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:172:8
171	        ), "Response data is null when it needs to be not-null for correct withdraw"
172	        assert isinstance(
173	            response.body, float
174	        ), "Response data type is not Double as expected for correct withdraw"
175	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:175:8
174	        ), "Response data type is not Double as expected for correct withdraw"
175	        assert math.isclose(
176	            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
177	        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
178	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:202:8
201	
202	        assert (
203	            response is not None
204	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
205	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:205:8
204	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
205	        assert (
206	            response.code == exception_code
207	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
208	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:208:8
207	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
208	        assert (
209	            response.body is None
210	        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
211	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:221:8
220	
221	        assert (
222	            response is not None
223	        ), "Response is null for getBalance on not connected account"
224	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:224:8
223	        ), "Response is null for getBalance on not connected account"
224	        assert (
225	            response.code == OperationResponse.CONNECTION_ERROR
226	        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
227	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:227:8
226	        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
227	        assert (
228	            response.body is None
229	        ), "Response data body should be None when no dataSource initialized"
230	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:247:8
246	
247	        assert response is not None, "Response is null for correct getBalance"
248	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:248:8
247	        assert response is not None, "Response is null for correct getBalance"
248	        assert (
249	            response.code == OperationResponse.SUCCEED
250	        ), "Response code is not succeed for correct getBalance"
251	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:251:8
250	        ), "Response code is not succeed for correct getBalance"
251	        assert (
252	            response.body is not None
253	        ), "Response data is null where it needs to be not null for correct getBalance"
254	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:254:8
253	        ), "Response data is null where it needs to be not null for correct getBalance"
254	        assert isinstance(
255	            response.body, float
256	        ), "Response data have incorrect type for correct getBalance"
257	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:257:8
256	        ), "Response data have incorrect type for correct getBalance"
257	        assert math.isclose(
258	            response.body, init_balance, rel_tol=1e-3
259	        ), "Response data is not equal to balance according to correct getBalance"
260	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:284:8
283	
284	        assert (
285	            response is not None
286	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
287	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:287:8
286	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
287	        assert (
288	            response.code == exception_code
289	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
290	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:290:8
289	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
290	        assert (
291	            response.body is None
292	        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
293	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:300:8
299	
300	        assert (
301	            correct_login == account.get_login()
302	        ), "account login is not equal to passed throw constructor"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:20:27
19	        correct_login = "someLogin"
20	        correct_password = "somePassword"
21	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:31:8
30	
31	        assert account is not None, "Account is null after succeed login"
32	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:32:8
31	        assert account is not None, "Account is null after succeed login"
32	        assert (
33	            account.active_session == session_id
34	        ), "Active session incorrect after correct login"
35	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:47:27
46	        correct_login = "someLogin"
47	        correct_password = "somePassword"
48	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:59:8
58	
59	        assert (
60	            excinfo.value.response.code == exception_code
61	        ), "Exception code is not relevant to server answer"
62	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:66:27
65	        correct_login = "someLogin"
66	        correct_password = "somePassword"
67	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:85:8
84	
85	        assert (
86	            a is not None
87	        ), "Login - logout - login sequence needs to be succeed but it is not"
88	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:92:27
91	        correct_login = "someLogin"
92	        correct_password = "somePassword"
93	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:111:8
110	        exc = excinfo.value
111	        assert (
112	            exc.response.code == OperationResponse.ALREADY_LOGGED
113	        ), "Logout failed after succeed local login"
114	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:118:27
117	        correct_login = "someLogin"
118	        correct_password = "somePassword"
119	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:136:8
135	
136	        assert (
137	            exc is not None
138	        ), "server returned not logged logout is not resulted by non-empty exeption"
139	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:139:8
138	        ), "server returned not logged logout is not resulted by non-empty exeption"
139	        assert (
140	            exc.response is not None
141	        ), "server returned not logged logout causes null response"
142	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:142:8
141	        ), "server returned not logged logout causes null response"
142	        assert (
143	            exc.response.code == OperationResponse.NOT_LOGGED
144	        ), "server returned not logged logout causes non NOT LOGGER return code"
145	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:149:27
148	        correct_login = "someLogin"
149	        correct_password = "somePassword"
150	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:160:8
159	        exc = exc_info.value
160	        assert (
161	            exc is not None
162	        ), "not logged logout is not resulted by non-empty exeption"
163	        assert exc.response is not None, "not logged logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:163:8
162	        ), "not logged logout is not resulted by non-empty exeption"
163	        assert exc.response is not None, "not logged logout causes null response"
164	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:164:8
163	        assert exc.response is not None, "not logged logout causes null response"
164	        assert (
165	            exc.response.code == OperationResponse.NOT_LOGGED
166	        ), "not logged logout causes non NOT LOGGER return code"
167	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:171:27
170	        correct_login = "someLogin"
171	        correct_password = "somePassword"
172	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:186:8
185	
186	        assert result is True, "Logout not succeed but it tends to be so"
187	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:198:27
197	        correct_login = "someLogin"
198	        correct_password = "somePassword"
199	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:215:8
214	        exc = exc_info.value
215	        assert (
216	            exc.response is not None
217	        ), "Exception responce object is null after incorrect login"
218	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:218:8
217	        ), "Exception responce object is null after incorrect login"
218	        assert (
219	            exc.response.code == exception_code
220	        ), "Exception code is not relevant to server answer"
221	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:225:27
224	        correct_login = "someLogin"
225	        correct_password = "somePassword"
226	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:245:8
244	
245	        assert (
246	            exc is not None
247	        ), "second attempt logout is not resulted by non-empty exeption"
248	        assert exc.response is not None, "second attempt logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:248:8
247	        ), "second attempt logout is not resulted by non-empty exeption"
248	        assert exc.response is not None, "second attempt logout causes null response"
249	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:249:8
248	        assert exc.response is not None, "second attempt logout causes null response"
249	        assert (
250	            exc.response.code == OperationResponse.NOT_LOGGED
251	        ), "second attempt logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:19:27
18	        correct_login = "someLogin"
19	        correct_password = "somePassword"
20	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:35:8
34	
35	        assert start_balance == ret_balance, "Start balance not equal to expected one"
36	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:40:27
39	        correct_login = "someLogin"
40	        correct_password = "somePassword"
41	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:66:8
65	
66	        assert (
67	            exc.response is not None
68	        ), "Exception responce is null during incorrect getBalance"
69	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:69:8
68	        ), "Exception responce is null during incorrect getBalance"
69	        assert (
70	            exc.response.code == OperationResponse.NOT_LOGGED
71	        ), "Exception code is not relevant to server answer during incorrect getBalance"
72	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:84:27
83	        correct_login = "someLogin"
84	        correct_password = "somePassword"
85	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:107:8
106	        error_message = OperationResponse.code_to_error_message(exception_code)
107	        assert (
108	            exc.response is not None
109	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
110	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:110:8
109	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
110	        assert (
111	            exc.response.code == exception_code
112	        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
113	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:117:27
116	        correct_login = "someLogin"
117	        correct_password = "somePassword"
118	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:133:8
132	
133	        assert (
134	            ret_balance == delta_correct_deposit
135	        ), "returned balance after correct deposit not equal to expected one"
136	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:140:27
139	        correct_login = "someLogin"
140	        correct_password = "somePassword"
141	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:160:8
159	
160	        assert (
161	            ret_balance == delta_correct_deposit
162	        ), "getBalance after correct deposit not equal to expected one"
163	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:167:27
166	        correct_login = "someLogin"
167	        correct_password = "somePassword"
168	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:194:8
193	
194	        assert (
195	            exc.response is not None
196	        ), "Exception responce is null for exception on incorrect deposit"
197	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:197:8
196	        ), "Exception responce is null for exception on incorrect deposit"
197	        assert (
198	            exc.response.code == OperationResponse.NOT_LOGGED
199	        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
200	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:204:27
203	        correct_login = "someLogin"
204	        correct_password = "somePassword"
205	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:238:8
237	
238	        assert (
239	            start_balance == balance_after
240	        ), "After not logged deposit balance was changed"
241	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:253:27
252	        correct_login = "someLogin"
253	        correct_password = "somePassword"
254	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:272:8
271	
272	        assert (
273	            exception_code == exc.response.code
274	        ), "Exception code is not relevant to server answer"
275	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:287:27
286	        correct_login = "someLogin"
287	        correct_password = "somePassword"
288	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:315:8
314	
315	        assert (
316	            start_balance == balance_after_deposit
317	        ), "After unsucceed not logged deposit balance was changed"
318	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:322:27
321	        correct_login = "someLogin"
322	        correct_password = "somePassword"
323	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:341:8
340	
341	        assert (
342	            exception.response is not None
343	        ), "Response is null for no-money call of withdraw"
344	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:344:8
343	        ), "Response is null for no-money call of withdraw"
344	        assert (
345	            exception.response.code == OperationResponse.NO_MONEY
346	        ), "Return code is not NO MONEY for no-money call of withdraw"
347	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:347:8
346	        ), "Return code is not NO MONEY for no-money call of withdraw"
347	        assert (
348	            exception.response.body == initial_balance
349	        ), "Response body does not contain initial balance for no-money call of withdraw"
350	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:354:27
353	        correct_login = "someLogin"
354	        correct_password = "somePassword"
355	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:375:8
374	
375	        assert (
376	            actual_balance == deposit_amount - withdraw_amount
377	        ), "Incorrect balance after successful withdraw"
378	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:382:27
381	        correct_login = "someLogin"
382	        correct_password = "somePassword"
383	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:408:8
407	
408	        assert ret_balance == (
409	            delta_deposit - delta_withdraw
410	        ), "getBalance after correct withdraw not equal to expected one"
411	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:415:27
414	        correct_login = "someLogin"
415	        correct_password = "somePassword"
416	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:439:8
438	
439	        assert (
440	            exc.response is not None
441	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
442	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:442:8
441	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
442	        assert (
443	            exc.response.code == OperationResponse.NOT_LOGGED
444	        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
445	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:449:27
448	        correct_login = "someLogin"
449	        correct_password = "somePassword"
450	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:481:8
480	
481	        assert (
482	            balance_after == start_balance
483	        ), "After not logged withdraw balance was changed"
484	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:496:27
495	        correct_login = "someLogin"
496	        correct_password = "somePassword"
497	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:515:8
514	
515	        assert (
516	            exc.response is not None
517	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
518	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:518:8
517	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
518	        assert (
519	            exc.response.code == exception_code
520	        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
521	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:533:27
532	        correct_login = "someLogin"
533	        correct_password = "somePassword"
534	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:561:8
560	
561	        assert (
562	            balance_after_withdraw == start_balance
563	        ), "After not logged withdraw the balance was changed"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:20:4
19	    restored = OperationResponse.from_string(response.to_result_string())
20	    assert restored.code == 0
21	    assert type(restored.body) is type(value)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:21:4
20	    assert restored.code == 0
21	    assert type(restored.body) is type(value)
22	    assert restored.body == value

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:22:4
21	    assert type(restored.body) is type(value)
22	    assert restored.body == value
23	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:31:4
30	    account = manager.register("user", "example")
31	    assert isinstance(account, Account)
32	    assert account.active_session == 0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:32:4
31	    assert isinstance(account, Account)
32	    assert account.active_session == 0
33	    assert manager.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:33:4
32	    assert account.active_session == 0
33	    assert manager.logout(account)
34	    auth.logout.assert_called_once_with("user", 0)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:42:4
41	    manager = AccountManager(auth, Mock(spec=IAccountDataSource))
42	    assert manager.register("user", "example") is None
43	    assert manager.get_exceptions()[-1].response.code == 4

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:43:4
42	    assert manager.register("user", "example") is None
43	    assert manager.get_exceptions()[-1].response.code == 4
44	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:54:8
53	        post.return_value.text = "0"
54	        assert getattr(client, method)(*args).code == 0
55	        assert post.call_args.kwargs["timeout"] == 10

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:55:8
54	        assert getattr(client, method)(*args).code == 0
55	        assert post.call_args.kwargs["timeout"] == 10
56	        assert post.call_args.kwargs.get("verify", True) is True

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:56:8
55	        assert post.call_args.kwargs["timeout"] == 10
56	        assert post.call_args.kwargs.get("verify", True) is True
57	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:64:8
63	    ):
64	        assert ApiClient("https://example.test").get_balance("user", 1).code == 11
65	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:69:4
68	def test_invalid_response_is_reported(text):
69	    assert OperationResponse.from_string(text).code == 5
70	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:75:4
74	    restored = OperationResponse.from_string(response.to_result_string())
75	    assert restored.body.body == 1.5
76	    assert "SUCCEED" in str(restored)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\test_regressions.py:76:4
75	    assert restored.body.body == 1.5
76	    assert "SUCCEED" in str(restored)

--------------------------------------------------

Code scanned:
	Total lines of code: 1356
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 192
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 33
		High: 159
Files skipped (0):
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16

```
