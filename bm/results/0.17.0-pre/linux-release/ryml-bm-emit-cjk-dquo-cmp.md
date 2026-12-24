## emit benchmark: cjk-dquo

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-cjk-dquo-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-cjk-dquo-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: cjk-dquo

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-cjk-dquo-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-cjk-dquo-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-dquo: MB/s](./ryml-bm-emit-cjk-dquo-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-cjk-dquo-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-dquo: CPU time](./ryml-bm-emit-cjk-dquo-cmp-cpu_time_ms.png)](./ryml-bm-emit-cjk-dquo-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: cjk-dquo                                   |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  675.88 |  86.28x |  8528.33% |          0.48 |       0.01x |     -98.84% |
| ryml.tree         | 1011.68 | 129.15x | 12815.16% |          0.32 |       0.01x |     -99.23% |
| fyaml_str_reserve |  265.37 |  33.88x |  3287.75% |          1.23 |       0.03x |     -97.05% |
| fyaml_str         |  268.02 |  34.22x |  3321.62% |          1.22 |       0.03x |     -97.08% |
| fyaml_ostream     |  229.04 |  29.24x |  2823.96% |          1.43 |       0.03x |     -96.58% |
| yamlcpp_          |    7.83 |   1.00x |     0.00% |         41.78 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

