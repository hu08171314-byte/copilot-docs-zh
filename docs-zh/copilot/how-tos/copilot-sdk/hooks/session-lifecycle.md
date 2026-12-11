# 会话生命周期挂钩

会话生命周期挂钩使你能够响应会话开始和结束事件。 使用它们来：

<!-- markdownlint-disable GHD046 GHD005 -->

<!-- Suppressed: GHD046 (outdated release terminology), GHD005 (hardcoded data variable) -->

* 在会话开始时初始化上下文
* 会话结束时清理资源
* 跟踪会话指标和分析
* 动态配置会话行为

## 会话启动挂钩

当会话开始时（新建或恢复），会调用 `onSessionStart` 钩子。

### 挂钩签名

<div class="ghd-codetabs">
<div class="ghd-codetab" data-lang="typescript" data-label="TypeScript"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">TypeScript</div>

```typescript
type SessionStartHandler = (
  input: SessionStartHookInput,
  invocation: HookInvocation
) => Promise<SessionStartHookOutput | null | undefined>;
```

</div>

<div class="ghd-codetab" data-lang="python" data-label="Python"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Python</div>

```python
SessionStartHandler = Callable[
    [SessionStartHookInput, dict[str, str]],
    Awaitable[SessionStartHookOutput | None]
]
```

</div>

<div class="ghd-codetab" data-lang="go" data-label="Go"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Go</div>

```golang
type SessionStartHandler func(
    input SessionStartHookInput,
    invocation HookInvocation,
) (*SessionStartHookOutput, error)
```

</div>

<div class="ghd-codetab" data-lang="dotnet" data-label=".NET"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">.NET</div>

```csharp
public delegate Task<SessionStartHookOutput?> SessionStartHandler(
    SessionStartHookInput input,
    HookInvocation invocation);
```

</div>

<div class="ghd-codetab" data-lang="java" data-label="Java"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Java</div>

```java
@FunctionalInterface
public interface SessionStartHandler {
    CompletableFuture<SessionStartHookOutput> handle(
        SessionStartHookInput input,
        HookInvocation invocation);
}
```

</div>

</div>

### 输入

| 领域              | 类型         | 说明              |
| --------------- | ---------- | --------------- |
| `timestamp`     | number     | 触发挂钩时的 Unix 时间戳 |
| `cwd`           | 字符串        | 当前工作目录          |
| `source`        |            |                 |
| `"startup"`     |            |                 |
| \|              |            |                 |
| `"resume"`      |            |                 |
| \|              |            |                 |
| `"new"`         |            |                 |
| 会话的启动方式         |            |                 |
| `initialPrompt` | 字符串 \| 未定义 | 提供的初始提示         |

### 输出

| 领域                  | 类型  | 说明           |
| ------------------- | --- | ------------ |
| `additionalContext` | 字符串 | 在会话开始时添加的上下文 |
| `modifiedConfig`    | 对象  | 替代会话配置       |

### 例子

#### 在启动时添加项目上下文

<div class="ghd-codetabs">
<div class="ghd-codetab" data-lang="typescript" data-label="TypeScript"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">TypeScript</div>

```typescript
const session = await client.createSession({
  hooks: {
    onSessionStart: async (input, invocation) => {
      console.log(`Session ${invocation.sessionId} started (${input.source})`);
      
      const projectInfo = await detectProjectType(input.cwd);
      
      return {
        additionalContext: `
This is a ${projectInfo.type} project.
Main language: ${projectInfo.language}
Package manager: ${projectInfo.packageManager}
        `.trim(),
      };
    },
  },
});
```

</div>

<div class="ghd-codetab" data-lang="python" data-label="Python"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Python</div>

```python
from copilot.session import PermissionHandler

async def on_session_start(input_data, invocation):
    print(f"Session {invocation['session_id']} started ({input_data['source']})")
    
    project_info = await detect_project_type(input_data["cwd"])
    
    return {
        "additionalContext": f"""
This is a {project_info['type']} project.
Main language: {project_info['language']}
Package manager: {project_info['packageManager']}
        """.strip()
    }

session = await client.create_session(on_permission_request=PermissionHandler.approve_all, hooks={"on_session_start": on_session_start})
```

</div>

</div>

#### 处理会话恢复

```typescript
const session = await client.createSession({
  hooks: {
    onSessionStart: async (input, invocation) => {
      if (input.source === "resume") {
        // Load previous session state
        const previousState = await loadSessionState(invocation.sessionId);
        
        return {
          additionalContext: `
Session resumed. Previous context:
- Last topic: ${previousState.lastTopic}
- Open files: ${previousState.openFiles.join(", ")}
          `.trim(),
        };
      }
      return null;
    },
  },
});
```

#### 加载用户首选项

```typescript
const session = await client.createSession({
  hooks: {
    onSessionStart: async () => {
      const preferences = await loadUserPreferences();
      
      const contextParts = [];
      
      if (preferences.language) {
        contextParts.push(`Preferred language: ${preferences.language}`);
      }
      if (preferences.codeStyle) {
        contextParts.push(`Code style: ${preferences.codeStyle}`);
      }
      if (preferences.verbosity === "concise") {
        contextParts.push("Keep responses brief and to the point.");
      }
      
      return {
        additionalContext: contextParts.join("\n"),
      };
    },
  },
});
```

## 会话结束钩子

会话结束时调用`onSessionEnd`钩子。

独立 SDK 会话在提示之间保持活动状态。 完成提示词后不会结束会话；请断开或释放该会话，以运行其结束钩子。

### 挂钩签名

<div class="ghd-codetabs">
<div class="ghd-codetab" data-lang="typescript" data-label="TypeScript"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">TypeScript</div>

```typescript
type SessionEndHandler = (
  input: SessionEndHookInput,
  invocation: HookInvocation
) => Promise<SessionEndHookOutput | null | undefined>;
```

</div>

<div class="ghd-codetab" data-lang="python" data-label="Python"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Python</div>

```python
SessionEndHandler = Callable[
    [SessionEndHookInput, dict[str, str]],
    Awaitable[SessionEndHookOutput | None]
]
```

</div>

<div class="ghd-codetab" data-lang="go" data-label="Go"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Go</div>

```golang
type SessionEndHandler func(
    input SessionEndHookInput,
    invocation HookInvocation,
) (*SessionEndHookOutput, error)
```

</div>

<div class="ghd-codetab" data-lang="dotnet" data-label=".NET"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">.NET</div>

```csharp
public delegate Task<SessionEndHookOutput?> SessionEndHandler(
    SessionEndHookInput input,
    HookInvocation invocation);
```

</div>

<div class="ghd-codetab" data-lang="java" data-label="Java"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Java</div>

```java
@FunctionalInterface
public interface SessionEndHandler {
    CompletableFuture<SessionEndHookOutput> handle(
        SessionEndHookInput input,
        HookInvocation invocation);
}
```

</div>

</div>

### 输入

| 领域             | 类型         | 说明              |
| -------------- | ---------- | --------------- |
| `timestamp`    | number     | 触发挂钩时的 Unix 时间戳 |
| `cwd`          | 字符串        | 当前工作目录          |
| `reason`       | 字符串        | 会话结束的原因（请参阅下文）  |
| `finalMessage` | 字符串 \| 未定义 | 会话中的最后一条消息      |
| `error`        | 字符串 \| 未定义 | 会话因错误结束时的错误消息   |

#### 结束原因

| 原因            | 说明          |
| ------------- | ----------- |
| `"complete"`  | 会话正常完成      |
| `"error"`     | 会话因错误而结束    |
| `"abort"`     | 会话已由用户或代码中止 |
| `"timeout"`   | 会话超时        |
| `"user_exit"` | 用户显式结束会话    |

### 输出

| 领域               | 类型        | 说明          |
| ---------------- | --------- | ----------- |
| `suppressOutput` | boolean   | 抑制最终会话输出    |
| `cleanupActions` | string\[] | 要执行的清理操作列表  |
| `sessionSummary` | 字符串       | 日志记录/分析会话摘要 |

### 例子

#### 跟踪会话指标

<div class="ghd-codetabs">
<div class="ghd-codetab" data-lang="typescript" data-label="TypeScript"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">TypeScript</div>

```typescript
const sessionStartTimes = new Map<string, number>();

const session = await client.createSession({
  hooks: {
    onSessionStart: async (input, invocation) => {
      sessionStartTimes.set(invocation.sessionId, input.timestamp);
      return null;
    },
    onSessionEnd: async (input, invocation) => {
      const startTime = sessionStartTimes.get(invocation.sessionId);
      const duration = startTime ? input.timestamp - startTime : 0;
      
      await recordMetrics({
        sessionId: invocation.sessionId,
        duration,
        endReason: input.reason,
      });
      
      sessionStartTimes.delete(invocation.sessionId);
      return null;
    },
  },
});
```

</div>

<div class="ghd-codetab" data-lang="python" data-label="Python"><div class="ghd-codetab-fallback-label" role="heading" aria-level="3">Python</div>

```python
from copilot.session import PermissionHandler

session_start_times = {}

async def on_session_start(input_data, invocation):
    session_start_times[invocation["session_id"]] = input_data["timestamp"]
    return None

async def on_session_end(input_data, invocation):
    start_time = session_start_times.get(invocation["session_id"])
    duration = input_data["timestamp"] - start_time if start_time else 0
    
    await record_metrics({
        "session_id": invocation["session_id"],
        "duration": duration,
        "end_reason": input_data["reason"],
    })
    
    session_start_times.pop(invocation["session_id"], None)
    return None

session = await client.create_session(on_permission_request=PermissionHandler.approve_all, hooks={
        "on_session_start": on_session_start,
        "on_session_end": on_session_end,
    })
```

</div>

</div>

#### 清理资源

```typescript
const sessionResources = new Map<string, { tempFiles: string[] }>();

const session = await client.createSession({
  hooks: {
    onSessionStart: async (input, invocation) => {
      sessionResources.set(invocation.sessionId, { tempFiles: [] });
      return null;
    },
    onSessionEnd: async (input, invocation) => {
      const resources = sessionResources.get(invocation.sessionId);
      
      if (resources) {
        // Clean up temp files
        for (const file of resources.tempFiles) {
          await fs.unlink(file).catch(() => {});
        }
        sessionResources.delete(invocation.sessionId);
      }
      
      console.log(`Session ${invocation.sessionId} ended: ${input.reason}`);
      return null;
    },
  },
});
```

#### 保存会话状态以供恢复

```typescript
const session = await client.createSession({
  hooks: {
    onSessionEnd: async (input, invocation) => {
      if (input.reason !== "error") {
        // Save state for potential resume
        await saveSessionState(invocation.sessionId, {
          endTime: input.timestamp,
          cwd: input.cwd,
          reason: input.reason,
        });
      }
      return null;
    },
  },
});
```

#### 日志会话摘要

```typescript
const sessionData: Record<string, { prompts: number; tools: number; startTime: number }> = {};

const session = await client.createSession({
  hooks: {
    onSessionStart: async (input, invocation) => {
      sessionData[invocation.sessionId] = { 
        prompts: 0, 
        tools: 0, 
        startTime: input.timestamp 
      };
      return null;
    },
    onUserPromptSubmitted: async (_, invocation) => {
      sessionData[invocation.sessionId].prompts++;
      return null;
    },
    onPreToolUse: async (_, invocation) => {
      sessionData[invocation.sessionId].tools++;
      return { permissionDecision: "allow" };
    },
    onSessionEnd: async (input, invocation) => {
      const data = sessionData[invocation.sessionId];
      console.log(`
Session Summary:
  ID: ${invocation.sessionId}
  Duration: ${(input.timestamp - data.startTime) / 1000}s
  Prompts: ${data.prompts}
  Tool calls: ${data.tools}
  End reason: ${input.reason}
      `.trim());
      
      delete sessionData[invocation.sessionId];
      return null;
    },
  },
});
```

## 智能体停止钩子

当顶级代理自然到达轮次末尾时，代理停止挂钩将运行。 它与`onSessionEnd`分开：会话仍处于活动状态，并且该挂钩可以请求另一个代理轮次。

| 语言                 | 处理程序             |
| ------------------ | ---------------- |
| Node.js/TypeScript | `onAgentStop`    |
| Python             | `on_agent_stop`  |
| Go                 | `OnAgentStop`    |
| .NET               | `OnAgentStop`    |
| Rust               | `on_agent_stop`  |
| Java               | `setOnAgentStop` |

### 输入

公共成员名称遵循各语言的大小写约定：

| Meaning                | Node.js/Python   | Go /.NET         | Rust               | Java                  |
| ---------------------- | ---------------- | ---------------- | ------------------ | --------------------- |
| : 代理停止的原因，例如`end_turn` | `stopReason`     | `StopReason`     | `stop_reason`      | `getStopReason()`     |
| 磁盘上会话记录的路径             | `transcriptPath` | `TranscriptPath` | `transcript_path`  | `getTranscriptPath()` |
| 先前的阻止决定是否已迫使其继续进行      | `stopHookActive` | `StopHookActive` | `stop_hook_active` | `getStopHookActive()` |

### 输出

不要返回任何输出，以使代理停止。 返回阻止决策，以将另一条用户消息加入队列并继续：

```json
{
  "decision": "block",
  "reason": "Run the final validation and fix any failures."
}
```

使用上面列出的活动停止成员，以避免重复阻止已因该挂钩而继续运行的代理。 运行时还会对连续的块决策次数设定上限。

## 最佳做法

1. **保持`onSessionStart`快速** - 用户正在等待会话准备就绪。

2. **处理所有可能的结束原因** - 不要假定会话都会正常结束；要处理错误和中止情况。

3. **清理资源** - 使用 `onSessionEnd` 释放会话期间分配的任何资源。

4. **存储最小状态** - 如果跟踪会话数据，请保持轻量级。

5. **使清理操作** - `onSessionEnd`具有幂等性；如果进程崩溃，可能不会调用该操作。

## 另见

* [使用挂钩](/zh/copilot/how-tos/copilot-sdk/hooks)
* [错误处理挂钩](/zh/copilot/how-tos/copilot-sdk/hooks/error-handling)
* [调试指南](/zh/copilot/how-tos/copilot-sdk/troubleshooting/debugging)