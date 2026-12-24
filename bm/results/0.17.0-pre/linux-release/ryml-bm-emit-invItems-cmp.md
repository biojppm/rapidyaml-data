## emit benchmark: invItems

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-invItems-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-invItems-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: invItems

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-invItems-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-invItems-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invItems: MB/s](./ryml-bm-emit-invItems-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-invItems-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invItems: CPU time](./ryml-bm-emit-invItems-cmp-cpu_time_ms.png)](./ryml-bm-emit-invItems-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                   emit benchmark: invItems                                   |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  532.43 |  74.69x | 7368.58% |        104.77 |       0.01x |     -98.66% |
| ryml.tree         |  565.43 |  79.31x | 7831.45% |         98.65 |       0.01x |     -98.74% |
| fyaml_str_reserve |   20.88 |   2.93x |  192.89% |       2671.54 |       0.34x |     -65.86% |
| fyaml_str         |   21.35 |   3.00x |  199.54% |       2612.25 |       0.33x |     -66.62% |
| fyaml_ostream     |   20.04 |   2.81x |  181.06% |       2784.03 |       0.36x |     -64.42% |
| yamlcpp_          |    7.13 |   1.00x |    0.00% |       7824.72 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

