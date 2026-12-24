## emit benchmark: compile_commands

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-compile_commands-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-compile_commands-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: compile_commands

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-compile_commands-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-compile_commands-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-compile_commands: MB/s](./ryml-bm-emit-compile_commands-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-compile_commands-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-compile_commands: CPU time](./ryml-bm-emit-compile_commands-cmp-cpu_time_ms.png)](./ryml-bm-emit-compile_commands-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                emit benchmark: compile_commands                               |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  735.05 | 112.36x | 11136.05% |          0.06 |       0.01x |     -99.11% |
| ryml.tree         |  658.20 | 100.61x |  9961.37% |          0.07 |       0.01x |     -99.01% |
| fyaml_str_reserve |  417.02 |  63.75x |  6274.63% |          0.11 |       0.02x |     -98.43% |
| fyaml_str         |  418.51 |  63.97x |  6297.35% |          0.11 |       0.02x |     -98.44% |
| fyaml_ostream     |  361.22 |  55.22x |  5421.57% |          0.13 |       0.02x |     -98.19% |
| yamlcpp_          |    6.54 |   1.00x |     0.00% |          7.16 |       1.00x |       0.00% |
| rapidjson_        |  752.04 | 114.96x | 11395.70% |          0.06 |       0.01x |     -99.13% |
| jsoncpp_          |  561.40 |  85.82x |  8481.55% |          0.08 |       0.01x |     -98.83% |
| nlohmann_         |  332.57 |  50.84x |  4983.68% |          0.14 |       0.02x |     -98.03% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

