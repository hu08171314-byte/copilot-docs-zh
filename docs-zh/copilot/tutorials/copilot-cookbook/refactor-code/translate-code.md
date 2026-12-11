# 将代码转换为其他编程语言

Copilot Chat 可帮助你重写代码以执行相同的操作，但使用不同的编程语言。

出于多种原因，你可能希望将代码从一种编程语言迁移到另一种编程语言。 每种编程语言都有其自身的优缺点，你可能希望利用另一种语言提供的特性。 例如，可能希望将代码移到性能更佳的语言，或者使用强类型化来帮助预防 Bug 的语言。

为了便于维护代码，你可能希望将代码迁移到在你的组织内更广泛使用的语言。 例如，如果你的组织中很少有人了解 Perl 这样的旧语言，你可能希望将仍在使用的任何 Perl 代码迁移到 Python 或 JavaScript 等更常见的语言。

Copilot 可以帮助你将代码从一种语言翻译成另一种语言。 转换独立文件（如脚本）非常简单。 本文对此过程进行了说明。

## 示例方案

以下 Perl 脚本提示用户输入文本文件的路径。 它会检查用户输入的内容，如果在该路径中找到文本文件，它将输出文件的字数和字符计数。

```perl copy id=perl-script
#!/usr/bin/perl
use strict;
use warnings;
use File::Spec;
use File::Basename;

print "Please enter the path to a local text file: ";
chomp(my $file_path = <STDIN>);

if ($file_path =~ /[`|;&<>(){}\[\]]/ || !File::Spec->file_name_is_absolute($file_path) && dirname($file_path) ne '.') {
    die "Invalid file path. Please provide a valid path.\n";
}
if (!-e $file_path) {
    die "File not found. Please provide an existing file path.\n";
}

open(my $fh, '<', $file_path) or die "Could not open file '$file_path': $!\n";

my $is_binary = 0;
while (read($fh, my $buffer, 1024)) {
    if ($buffer =~ /[^\x09\x0A\x0D\x20-\x7E]/) {
        $is_binary = 1;
        last;
    }
}
close($fh);

if ($is_binary) {
    die "The file '$file_path' is a binary file. Please provide a text file.\n";
}

open($fh, '<', $file_path) or die "Could not open file '$file_path': $!\n";
my $content = do { local $/; <$fh> };
close($fh);

my $word_count = scalar(split /\s+/, $content);
my $char_count = length($content);

print "The file '$file_path' contains $word_count words and $char_count characters.\n";
```

## 示例提示

```copilot copy prompt ref=perl-script
Tell me how I can convert this Perl script to TypeScript. The functionality and output of the new script should be exactly the same as the existing one. Also tell me how to run the new file using Node.
```

## 示例响应

Copilot 生成以下 TypeScript 代码。

> [!NOTE]
> Copilot Chat 响应是不确定的，因此你可能会得到与此处所示的响应不同的响应。

```typescript copy
import * as fs from 'fs';
import * as path from 'path';
import * as readline from 'readline';

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

rl.question('Please enter the path to a local text file: ', (filePath) => {
    rl.close();

    if (/[`|;&<>(){}\[\]]/.test(filePath) || (!path.isAbsolute(filePath) && path.dirname(filePath) !== '.')) {
        console.error('Invalid file path. Please provide a valid path.');
        process.exit(1);
    }

    if (!fs.existsSync(filePath)) {
        console.error('File not found. Please provide an existing file path.');
        process.exit(1);
    }

    const fileBuffer = fs.readFileSync(filePath);
    const isBinary = fileBuffer.some(byte => byte < 9 || (byte > 13 && byte < 32) || byte > 126);

    if (isBinary) {
        console.error(`The file '${filePath}' is a binary file. Please provide a text file.`);
        process.exit(1);
    }

    const content = fileBuffer.toString('utf-8');
    const wordCount = content.split(/\s+/).length;
    const charCount = content.length;

    console.log(`The file '${filePath}' contains ${wordCount} words and ${charCount} characters.`);
});
```

将此文件保存为 `wordcount.ts`。

Copilot 继续说明如何使用 Node 运行新文件。

1. 安装 Node.js：\*\*\*\* 如果尚未安装 Node.js，请从官方网站下载并进行安装：<https://nodejs.org/。>

2. 安装 TypeScript：\*\*\*\*

   ```shell
   npm install -g typescript
   ```

3. 编译 TypeScript 代码\*\*\*\*：

   ```shell
   tsc wordcount.ts
   ```

   这将在相同目录中创建 `wordcount.js` 文件。

4. 使用 Node.js 运行 JavaScript 文件\*\*\*\*：

   ```shell
   node wordcount.js
   ```

## 延伸阅读

* [GitHub Copilot的提示工程](/zh/copilot/concepts/prompting-and-context/prompt-engineering)
* [使用 GitHub Copilot 的最佳做法](/zh/copilot/get-started/best-practices)