## emit benchmark: invUniqueNames

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-invUniqueNames-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-invUniqueNames-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: invUniqueNames

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-invUniqueNames-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-invUniqueNames-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invUniqueNames: MB/s](./ryml-bm-emit-invUniqueNames-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-invUniqueNames-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invUniqueNames: CPU time](./ryml-bm-emit-invUniqueNames-cmp-cpu_time_ms.png)](./ryml-bm-emit-invUniqueNames-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                emit benchmark: invUniqueNames                                |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  599.71 |  84.61x | 8361.09% |         40.73 |       0.01x |     -98.82% |
| ryml.tree         |  621.80 |  87.73x | 8672.80% |         39.28 |       0.01x |     -98.86% |
| fyaml_str_reserve |   20.10 |   2.84x |  183.60% |       1215.14 |       0.35x |     -64.74% |
| fyaml_str         |   20.28 |   2.86x |  186.09% |       1204.58 |       0.35x |     -65.05% |
| fyaml_ostream     |   19.85 |   2.80x |  180.11% |       1230.30 |       0.36x |     -64.30% |
| yamlcpp_          |    7.09 |   1.00x |    0.00% |       3446.17 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

